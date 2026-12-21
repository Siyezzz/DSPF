import csv
import hashlib
import io
import re
from decimal import Context, Decimal, ROUND_HALF_EVEN, localcontext
from pathlib import Path
from typing import TypedDict

from style_snapshot import RETURN_COLUMNS, read_month


class Metric(TypedDict):
    value: str
    unit: str
    label: str


def _decimal(value: object, field: str) -> Decimal:
    if not isinstance(value, str) or not re.fullmatch(r"[+-]?[0-9]+(?:\.[0-9]+)?", value.strip()):
        raise ValueError(f"{field}: expected a finite decimal string in regular notation")
    return Decimal(value.strip())


def _precision(values: list[Decimal]) -> int:
    integers = max(max(value.adjusted() + 1, 1) for value in values)
    fractions = max(max(-int(value.as_tuple().exponent), 0) for value in values)
    return max(64, 24 * (integers + fractions + 4))


def _context(precision: int) -> Context:
    return Context(prec=precision, rounding=ROUND_HALF_EVEN)


def _sleeves(value: object, field: str, weights: bool = False) -> dict[str, Decimal]:
    if not isinstance(value, dict) or set(value) != set(RETURN_COLUMNS):
        raise ValueError(f"{field}: require exactly the six return sleeves, without missing or unknown names")
    result = {column: _decimal(value[column], f"{field}.{column}") for column in RETURN_COLUMNS}
    if weights:
        with localcontext(_context(_precision(list(result.values())))):
            if any(weight < 0 for weight in result.values()) or sum(result.values(), Decimal(0)) != 1:
                raise ValueError(f"{field}: nonnegative weights must sum exactly to 1")
    return result


def _month(value: object, field: str) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{field}: expected YYYY-MM")
    try:
        read_month(value)
    except ValueError as exc:
        raise ValueError(f"{field}: {exc}") from exc
    return value


def _index(month: str) -> int:
    return (int(month[:4]) - 1) * 12 + int(month[5:]) - 1


def _period(index: int) -> str:
    year, month = divmod(index, 12)
    return f"{year + 1:04d}-{month + 1:02d}"


def _text(value: Decimal) -> str:
    if not value:
        return "0"
    result = format(value, "f")
    return result.rstrip("0").rstrip(".") if "." in result else result


def _read_source(source: Path, units: str) -> tuple[bytes, dict[str, tuple[int, dict[str, Decimal]]]]:
    raw = source.read_bytes()
    reader = csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    rows: dict[str, tuple[int, dict[str, Decimal]]] = {}
    try:
        headers = next(reader, None)
        required = ("Date", *RETURN_COLUMNS)
        if headers is None or len(headers) != len(required) or set(headers) != set(required):
            raise ValueError("CSV must contain exactly Date and the six unique return column names")
        indexes = {column: headers.index(column) for column in required}
        while True:
            line = reader.line_num + 1
            row = next(reader, None)
            if row is None:
                break
            if not row or (len(row) == 1 and not row[0].strip()):
                continue
            if len(row) != len(headers):
                raise ValueError(f"CSV line {line}: expected exactly seven fields")
            month = _month(row[indexes["Date"]], f"CSV line {line} Date")
            if month in rows:
                raise ValueError(f"CSV line {line}: duplicate observation month {month}")
            returns = {}
            for column in RETURN_COLUMNS:
                value = _decimal(row[indexes[column]], f"CSV line {line}, {month}, {column}")
                if value in (Decimal("-99.99"), Decimal("-999")):
                    raise ValueError(f"CSV line {line}, {month}, {column}: provider missing-value token")
                if (units == "percent" and value < -100) or (units == "decimal" and value < -1):
                    raise ValueError(f"CSV line {line}, {month}, {column}: return is below a total loss")
                returns[column] = value
            rows[month] = (line, returns)
    except csv.Error as exc:
        raise ValueError(f"malformed CSV: {exc}") from exc
    if not rows:
        raise ValueError("CSV contains no observations")
    return raw, rows


def _weighted(weights: dict[str, Decimal], returns: dict[str, Decimal]) -> Decimal:
    return sum((weights[column] * returns[column] for column in RETURN_COLUMNS), Decimal(0))


def _put(metrics: dict[str, Metric], metric_id: str, value: Decimal, unit: str, label: str) -> None:
    metrics[metric_id] = {"value": _text(value), "unit": unit, "label": label}


def _ratio(numerator: Decimal, denominator: Decimal) -> Decimal:
    with localcontext(_context(50)):
        return numerator / denominator


def _volatility(returns: list[Decimal]) -> Decimal:
    count = Decimal(len(returns))
    total = sum(returns, Decimal(0))
    numerator = count * sum((value * value for value in returns), Decimal(0)) - total * total
    denominator = count * (count - 1)
    with localcontext(_context(50)):
        return (numerator / denominator).sqrt() * Decimal(12).sqrt()


def analyze(request: dict[str, object], source: Path) -> dict[str, object]:
    if not isinstance(request, dict):
        raise ValueError("request must be an object")
    month = _month(request.get("month"), "month")
    units = request.get("units")
    if not isinstance(units, str) or units not in ("percent", "decimal", "source"):
        raise ValueError("units must be percent, decimal, or source")
    metadata = {}
    for key in ("source_label", "source_url", "retrieved_at"):
        value = request.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key} must be a nonempty string")
        metadata[key] = value.strip()
    weights = {name: _sleeves(request.get(name), name, True) for name in ("portfolio", "benchmark")}
    horizons = request.get("horizons")
    if (
        not isinstance(horizons, list)
        or not horizons
        or any(type(value) is not int or value not in (1, 3, 12) for value in horizons)
        or len(set(horizons)) != len(horizons)
    ):
        raise ValueError("horizons must be a nonempty list of unique integers from 1, 3, 12")
    requested_scenarios = request.get("scenarios")
    if not isinstance(requested_scenarios, list):
        raise ValueError("scenarios must be a list")
    scenarios: dict[str, tuple[str, dict[str, Decimal]]] = {}
    for scenario in requested_scenarios:
        if not isinstance(scenario, dict) or set(scenario) != {"name", "shocks"}:
            raise ValueError("each scenario must contain exactly name and shocks")
        name = scenario["name"]
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*", name):
            raise ValueError("scenario name must be a safe letters-digits-dash slug")
        slug = name.lower()
        if slug in scenarios:
            raise ValueError(f"duplicate scenario slug: {slug}")
        scenarios[slug] = (name, _sleeves(scenario["shocks"], f"scenario.{slug}.shocks"))
    if units == "source" and scenarios:
        raise ValueError("scenarios require declared percent or decimal units, not source units")
    raw, rows = _read_source(source, units)
    if month not in rows:
        raise ValueError(f"missing requested observation month: {month}")
    end = _index(month)
    first = min(_index(period) for period in rows if period <= month)
    periods = [_period(index) for index in range(max(first, end - 11), end + 1)]
    missing = [period for period in periods if period not in rows]
    if missing:
        raise ValueError(f"missing consecutive observation month(s): {', '.join(missing)}")
    amounts = [value for allocation in weights.values() for value in allocation.values()]
    amounts.extend(value for period in periods for value in rows[period][1].values())
    amounts.extend(value for _, shocks in scenarios.values() for value in shocks.values())
    with localcontext(_context(_precision(amounts))):
        metrics: dict[str, Metric] = {}
        unavailable: list[dict[str, str]] = []
        observations: list[dict[str, object]] = []
        series: dict[str, list[Decimal]] = {name: [] for name in weights}
        wealth = {name: Decimal(1) for name in weights}
        peaks = wealth.copy()
        maximum_drawdown = {name: Decimal(0) for name in weights}
        scale = Decimal(100) if units == "percent" else Decimal(1)
        metric_unit = "%" if units == "percent" else units
        difference_unit = "percentage points" if units == "percent" else metric_unit
        for period in periods:
            line, returns = rows[period]
            monthly = {name: _weighted(allocation, returns) for name, allocation in weights.items()}
            active = monthly["portfolio"] - monthly["benchmark"]
            spreads = {
                "small": returns[RETURN_COLUMNS[2]] - returns[RETURN_COLUMNS[0]],
                "big": returns[RETURN_COLUMNS[5]] - returns[RETURN_COLUMNS[3]],
            }
            observation: dict[str, object] = {
                "month": period,
                "csv_line": line,
                "returns": {column: _text(returns[column]) for column in RETURN_COLUMNS},
                "portfolio_return": _text(monthly["portfolio"]),
                "benchmark_return": _text(monthly["benchmark"]),
                "active_return": _text(active),
                "spreads": {size: _text(value) for size, value in spreads.items()},
            }
            for name, value in monthly.items():
                series[name].append(value)
                _put(metrics, f"observation.{period}.{name}", value, metric_unit, f"{period} {name} monthly rebalanced return")
                if units != "source":
                    wealth[name] *= 1 + value / scale
                    peaks[name] = max(peaks[name], wealth[name])
                    drawdown = _ratio(peaks[name] - wealth[name], peaks[name]) * scale
                    maximum_drawdown[name] = max(maximum_drawdown[name], drawdown)
                    observation[f"{name}_wealth"] = _text(wealth[name])
                    observation[f"{name}_drawdown"] = _text(drawdown)
                    _put(metrics, f"observation.{period}.{name}_wealth", wealth[name], "wealth_index", f"{period} {name} wealth; initial wealth 1 before {periods[0]}")
                    _put(metrics, f"observation.{period}.{name}_drawdown", drawdown, metric_unit, f"{period} {name} drawdown magnitude within the selected window")
            _put(metrics, f"observation.{period}.active", active, difference_unit, f"{period} portfolio minus benchmark return")
            for size, value in spreads.items():
                _put(metrics, f"observation.{period}.{size}_spread", value, difference_unit, f"{period} {size} high minus low book-to-market spread")
            observations.append(observation)
        for name in weights:
            _put(metrics, f"{name}.monthly_return", series[name][-1], metric_unit, f"{month} {name} fixed-weight rebalanced monthly return")
        _put(metrics, "active.monthly_return", series["portfolio"][-1] - series["benchmark"][-1], difference_unit, f"{month} portfolio minus benchmark monthly return")
        for size, low, high in (("small", 0, 2), ("big", 3, 5)):
            _put(metrics, f"{size}.spread", rows[month][1][RETURN_COLUMNS[high]] - rows[month][1][RETURN_COLUMNS[low]], difference_unit, f"{month} {size} high minus low book-to-market spread")
        groups = {"small": (0, 1, 2), "big": (3, 4, 5), "value": (2, 5), "growth": (0, 3), "middle": (1, 4)}
        for name, allocation in weights.items():
            for group, indexes in groups.items():
                exposure = sum((allocation[RETURN_COLUMNS[index]] for index in indexes), Decimal(0))
                _put(metrics, f"{name}.{group}_exposure", exposure, "decimal", f"Assumed {name} {group} sleeve weight")
            concentration = sum((value * value for value in allocation.values()), Decimal(0))
            _put(metrics, f"{name}.concentration", concentration, "decimal", f"Assumed {name} gross concentration; sum of squared sleeve weights")
        for horizon in sorted(horizons):
            reason = ""
            if units == "source" and horizon > 1:
                reason = "Compounding requires declared percent or decimal units; source units are undeclared."
            elif horizon > len(periods):
                reason = f"Need {horizon} consecutive months ending {month}; only {len(periods)} are available from the beginning of the source."
            if reason:
                unavailable.extend({"metric_id": f"horizon.{horizon}.{name}", "reason": reason} for name in ("portfolio", "benchmark", "active"))
                continue
            cumulative = {}
            for name, returns in series.items():
                total = Decimal(1)
                if horizon == 1:
                    cumulative[name] = returns[-1]
                else:
                    for value in returns[-horizon:]:
                        total *= 1 + value / scale
                    cumulative[name] = (total - 1) * scale
                _put(metrics, f"horizon.{horizon}.{name}", cumulative[name], metric_unit, f"{horizon}-month trailing {name} return ending {month}")
            _put(metrics, f"horizon.{horizon}.active", cumulative["portfolio"] - cumulative["benchmark"], difference_unit, f"{horizon}-month trailing portfolio minus benchmark cumulative return ending {month}")
        for name, returns in series.items():
            if units == "source":
                for suffix in ("max_drawdown", "annualized_volatility"):
                    unavailable.append({"metric_id": f"{name}.{suffix}", "reason": "Wealth and annualized risk require declared percent or decimal units; source units are undeclared."})
                continue
            _put(metrics, f"{name}.max_drawdown", maximum_drawdown[name], metric_unit, f"{name.capitalize()} maximum drawdown magnitude from initial wealth 1; {periods[0]} through {month}")
            if len(returns) < 2:
                unavailable.append({"metric_id": f"{name}.annualized_volatility", "reason": "Sample realized volatility requires at least two monthly returns."})
            else:
                _put(metrics, f"{name}.annualized_volatility", _volatility(returns), metric_unit, f"{name.capitalize()} historical annualized realized volatility; sample ddof=1, sqrt(12), {periods[0]} through {month}; not a forecast")
        for slug, (name, shocks) in scenarios.items():
            impacts = {role: _weighted(allocation, shocks) for role, allocation in weights.items()}
            for role, value in impacts.items():
                _put(metrics, f"scenario.{slug}.{role}", value, metric_unit, f"Hypothetical linear {name} {role} impact; not a forecast")
            _put(metrics, f"scenario.{slug}.active", impacts["portfolio"] - impacts["benchmark"], difference_unit, f"Hypothetical linear {name} portfolio minus benchmark impact; not a forecast")
        return {
            "schema_version": "1.0",
            "month": month,
            "units": units,
            "source": {
                "file": source.name,
                "sha256": hashlib.sha256(raw).hexdigest(),
                "label": metadata["source_label"],
                "url": metadata["source_url"],
                "retrieved_at": metadata["retrieved_at"],
            },
            "metrics": metrics,
            "observations": observations,
            "unavailable": unavailable,
            "limitations": [
                "Weights are supplied mandate assumptions, not verified client holdings; fees, costs, taxes and implementation constraints are excluded.",
                "Portfolio and benchmark rebalance to the same specified weights each month; active returns are arithmetic portfolio minus benchmark differences.",
                "High/low book-to-market sleeves are value/growth proxies; middle book-to-market exposure is reported separately.",
                f"At most 12 consecutive monthly observations enter calculations: {periods[0]} through {month}. Future observations never enter metrics.",
                "The digest binds every raw source byte, including rows outside the observation window; the source is read without modification.",
                "Observation dates and retrieval metadata do not establish publication timing or point-in-time availability; publication timing is unknown.",
                (
                    "Source units are undeclared: compounded horizons, wealth risk and scenarios are unavailable. See unavailable for metric-specific reasons."
                    if units == "source" else
                    f"Requested {units} units permit compounding, wealth risk and scenarios, subject to observation coverage; the normalized CSV does not independently verify this unit declaration. Calculated values use that assumption; unavailable lists missing metrics and their reasons."
                ),
                "Percent returns, drawdowns and volatility use %; percent-unit spreads and portfolio-minus-benchmark differences use percentage points. Decimal amounts and all sleeve weights are fractions.",
                "Drawdown is a nonnegative loss magnitude measured from unit wealth 1 immediately before the selected window, including any first-month loss.",
                "Annualized volatility is historical realized sample volatility with ddof=1 times sqrt(12), using only the selected observations; it is not a forecast.",
                "Division-based risk metrics and square roots use 50 significant decimal digits with half-even rounding; finite weighted sums and compounded returns use sufficient precision for exact decimal arithmetic.",
                "Scenario shocks use the declared return units and fixed weights for hypothetical linear impacts, without compounding or probability estimates; they are not forecasts or trade instructions.",
            ],
        }
