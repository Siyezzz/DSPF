import calendar
import csv
import io
import re
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

from .common import QTError, integer, keys, load, require, sha, text, timestamp


def number(value, name, minimum="0", maximum=None):
    require(isinstance(value, str) and re.fullmatch(r"-?\d+(\.\d+)?", value) is not None, f"{name} must be a finite decimal string")
    try:
        result = Decimal(value)
    except InvalidOperation as error:
        raise QTError(f"invalid {name}") from error
    require(result.is_finite() and result >= Decimal(minimum) and (maximum is None or result <= Decimal(maximum)), f"{name} outside permitted range")
    return result


def month(value):
    require(isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}", value) is not None, "month requires YYYY-MM")
    try:
        parsed = datetime.strptime(value, "%Y-%m")
    except ValueError as error:
        raise QTError(f"invalid month: {value}") from error
    return parsed.year * 12 + parsed.month - 1


def validate(value):
    keys(value, {"schema_version", "mandate", "data", "strategy", "split", "policy", "stress"}, "configuration")
    require(value["schema_version"] == 1, "unsupported configuration schema")
    mandate = value["mandate"]
    keys(mandate, {"title", "hypothesis", "scope", "data_kind", "limitations"}, "mandate")
    for name in ("title", "hypothesis"):
        text(mandate[name], name)
    require(mandate["scope"] == "research-only" and mandate["data_kind"] in ("synthetic", "user-supplied"), "unsupported mandate scope or data kind")
    require(isinstance(mandate["limitations"], list) and mandate["limitations"], "explicit limitations are required")
    for item in mandate["limitations"]:
        text(item, "limitation")
    data = value["data"]
    keys(data, {"path", "sha256", "price_basis", "adjustment_caveat", "provenance", "timezone", "currency", "calendar", "lot_size"}, "data")
    for name in ("path", "adjustment_caveat", "provenance", "currency"):
        text(data[name], name)
    require(re.fullmatch(r"[a-f0-9]{64}", data["sha256"]) is not None, "data sha256 is required")
    require(data["price_basis"] == "adjusted-ohlc", "declare adjusted OHLC prices explicitly")
    require(data["timezone"] == "UTC" and data["calendar"] == "synthetic-month-boundaries", "only declared UTC synthetic month-boundary execution calendar is supported")
    integer(data["lot_size"], "lot_size", 1, 100000)
    strategy = value["strategy"]
    keys(strategy, {"family", "lookback", "top_k", "execution_lag_months", "initial_cash", "commission_rate", "minimum_commission", "sell_tax_rate", "slippage_bps"}, "strategy")
    require(strategy["family"] == "lagged-monthly-momentum", "unsupported strategy family")
    for name in ("lookback", "top_k", "execution_lag_months"):
        integer(strategy[name], name, 1, 120)
    cash = number(strategy["initial_cash"], "initial_cash", "0.01", "1000000000000")
    require(cash == cash.quantize(Decimal("0.01")), "initial_cash must have cent precision")
    number(strategy["commission_rate"], "commission_rate", "0", "0.1")
    number(strategy["minimum_commission"], "minimum_commission", "0", str(cash))
    number(strategy["sell_tax_rate"], "sell_tax_rate", "0", "0.1")
    number(strategy["slippage_bps"], "slippage_bps", "0", "1000")
    split = value["split"]
    keys(split, {"train_end", "oos_start"}, "split")
    require(month(split["oos_start"]) == month(split["train_end"]) + 1, "train/OOS split must be contiguous and frozen")
    policy = value["policy"]
    keys(policy, {"max_elapsed_seconds", "max_task_wait_seconds", "max_stage_attempts", "max_rounds", "clean_reviews_required", "host_evidence"}, "policy")
    integer(policy["max_elapsed_seconds"], "max_elapsed_seconds", 1, 31536000)
    integer(policy["max_task_wait_seconds"], "max_task_wait_seconds", 1, policy["max_elapsed_seconds"])
    integer(policy["max_stage_attempts"], "max_stage_attempts", 1, 20)
    integer(policy["max_rounds"], "max_rounds", 2, 20)
    require(type(policy["clean_reviews_required"]) is int and policy["clean_reviews_required"] == 2, "fixed acceptance requires two clean full reviews")
    require(policy["host_evidence"] in ("kimi-native", "copilot-native", "constructed-test"), "explicit host evidence class required")
    stress = value["stress"]
    keys(stress, {"lookbacks", "top_k", "cost_multipliers", "extra_lag_months"}, "stress")
    for name in stress:
        require(isinstance(stress[name], list) and stress[name], f"required stress grid is empty: {name}")
        require(len(stress[name]) == len(set(stress[name])) and len(stress[name]) <= 12, "stress grid entries must be unique and bounded")
    for name in ("lookbacks", "top_k", "extra_lag_months"):
        for item in stress[name]:
            integer(item, name, 1, 120)
    for value_ in stress["cost_multipliers"]:
        require(number(value_, "cost multiplier", "1", "10") > 1, "cost stress multiplier must exceed one")
    require(any(x != strategy["lookback"] for x in stress["lookbacks"]) or any(x != strategy["top_k"] for x in stress["top_k"]), "sensitivity must include a different specification")
    return value


def read_config(path):
    path = Path(path).resolve()
    value = validate(load(path))
    data = Path(value["data"]["path"])
    if not data.is_absolute():
        data = path.parent / data
    require(data.is_file() and not data.is_symlink(), "explicit data path is not a regular file")
    data = data.resolve()
    require(sha(data) == value["data"]["sha256"], "raw data SHA-256 mismatch")
    return value, data


def read_bars(path, config):
    import hashlib
    raw = Path(path).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == config["data"]["sha256"], "raw input changed")
    try:
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
        expected = ["month", "symbol", "adjusted_open", "adjusted_high", "adjusted_low", "adjusted_close", "volume", "available_at"]
        require(reader.fieldnames == expected, "OHLCV columns/order must match declared schema exactly")
        rows = list(reader)
    except (OSError, UnicodeError, csv.Error) as error:
        raise QTError(f"invalid OHLCV: {error}") from error
    require(rows, "empty OHLCV data")
    bars = {}
    previous = None
    for line, row in enumerate(rows, 2):
        require(set(row) == set(expected) and all(isinstance(x, str) and x.strip() == x for x in row.values()), f"malformed OHLCV row {line}")
        serial = month(row["month"])
        symbol = row["symbol"]
        require(re.fullmatch(r"[A-Z][A-Z0-9_.-]{0,15}", symbol) is not None, "invalid symbol")
        key = (serial, symbol)
        require(previous is None or key > previous, "OHLCV must be unique and ordered by month, symbol")
        previous = key
        prices = {name: number(row[f"adjusted_{name}"], name, "0.000001", "1000000000") for name in ("open", "high", "low", "close")}
        require(prices["low"] <= min(prices["open"], prices["close"]) <= max(prices["open"], prices["close"]) <= prices["high"], "invalid OHLC range")
        require(all(x == x.quantize(Decimal("0.000001")) for x in prices.values()), "prices permit at most six decimal places")
        require(re.fullmatch(r"[1-9]\d*", row["volume"]) is not None, "volume must be a positive integer")
        year, m = divmod(serial, 12)
        m += 1
        close_at = datetime(year, m, calendar.monthrange(year, m)[1], 16, tzinfo=timezone.utc)
        available = timestamp(row["available_at"])
        require(available >= close_at, "a monthly close cannot be available before the bar closes")
        bars.setdefault(row["month"], {})[symbol] = prices | {"volume": int(row["volume"]), "available_at": available.isoformat(), "line": line}
    months = list(bars)
    require(all(month(b) == month(a) + 1 for a, b in zip(months, months[1:])), "missing calendar month")
    universe = set(bars[months[0]])
    require(all(set(items) == universe for items in bars.values()), "unbalanced or missing symbol history; no imputation")
    require(max([config["strategy"]["top_k"], *config["stress"]["top_k"]]) <= len(universe), "top_k exceeds declared universe")
    warmup = max([config["strategy"]["lookback"], *config["stress"]["lookbacks"]]) + config["strategy"]["execution_lag_months"] + max(config["stress"]["extra_lag_months"])
    require(len(months) > warmup + 2, "insufficient history for all preregistered stresses")
    require(config["split"]["train_end"] in bars and config["split"]["oos_start"] in bars, "split lies outside observed history")
    require(months.index(config["split"]["train_end"]) >= warmup and months.index(config["split"]["oos_start"]) < len(months) - 1, "train and OOS require usable history")
    return bars
