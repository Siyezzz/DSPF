from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP, localcontext
from itertools import product

from .common import digest, require, timestamp
from .config import month, read_bars
from .strategy import select


ZERO = Decimal(0)
CENT = Decimal("0.01")


def money(value):
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def rendered(value):
    if isinstance(value, Decimal):
        return format(value, "f")
    if isinstance(value, dict):
        return {key: rendered(item) for key, item in value.items()}
    if isinstance(value, list):
        return [rendered(item) for item in value]
    return value


def statistics(rows, initial):
    returns = [Decimal(item["return"]) for item in rows]
    wealth = initial
    peak = initial
    drawdown = ZERO
    for value in returns:
        wealth *= 1 + value
        peak = max(peak, wealth)
        drawdown = min(drawdown, wealth / peak - 1)
    mean = sum(returns, ZERO) / len(returns) if returns else None
    volatility = (sum(((x - mean) ** 2 for x in returns), ZERO) / (len(returns) - 1)).sqrt() if len(returns) > 1 else None
    sharpe = mean / volatility * Decimal(12).sqrt() if volatility else None
    return rendered({"months": len(rows), "initial_wealth": initial, "ending_wealth": money(wealth), "total_return": wealth / initial - 1 if returns else ZERO, "maximum_drawdown": drawdown, "monthly_sample_volatility": volatility, "annualized_sharpe_zero_rf": sharpe, "sharpe_unavailable_reason": None if sharpe is not None else "insufficient observations or zero sample volatility", "turnover_sum": sum((Decimal(row["turnover"]) for row in rows), ZERO)})


def simulate(config, bars, lookback=None, top_k=None, cost_multiplier="1", extra_lag=0):
    with localcontext() as context:
        context.prec = 50
        return _simulate(config, bars, lookback, top_k, cost_multiplier, extra_lag)


def _simulate(config, bars, lookback, top_k, cost_multiplier, extra_lag):
    settings = config["strategy"]
    lookback = settings["lookback"] if lookback is None else lookback
    top_k = settings["top_k"] if top_k is None else top_k
    lag = settings["execution_lag_months"] + extra_lag
    multiplier = Decimal(cost_multiplier)
    lot = config["data"]["lot_size"]
    commission_rate = Decimal(settings["commission_rate"]) * multiplier
    minimum = Decimal(settings["minimum_commission"]) * multiplier
    tax_rate = Decimal(settings["sell_tax_rate"]) * multiplier
    slip = Decimal(settings["slippage_bps"]) * multiplier / 10000
    require(slip < 1, "stressed slippage must be less than 100 percent")
    cash = Decimal(settings["initial_cash"])
    initial = cash
    symbols = sorted(next(iter(bars.values())))
    holdings = {symbol: 0 for symbol in symbols}
    months = list(bars)
    ledger = []
    curve = []
    signals = []
    previous_wealth = initial
    total_fees = ZERO
    total_tax = ZERO
    total_slippage = ZERO
    for index, label in enumerate(months):
        current = bars[label]
        serial = month(label)
        year, m = divmod(serial, 12)
        fill_at = f"{year:04d}-{m + 1:02d}-01T09:30:00+00:00"
        marked = cash + sum((current[symbol]["open"] * qty for symbol, qty in holdings.items()), ZERO)
        traded = ZERO
        signal_index = index - lag
        if signal_index >= lookback:
            signal_month = months[signal_index]
            available = max(timestamp(bars[months[j]][symbol]["available_at"]) for j in range(signal_index - lookback, signal_index + 1) for symbol in symbols)
            require(signal_index < index, "same-close execution forbidden")
            if available < timestamp(fill_at):
                histories = {symbol: [str(bars[months[j]][symbol]["close"]) for j in range(signal_index - lookback, signal_index + 1)] for symbol in symbols}
                selected, scores = select(histories, lookback, top_k)
                target = marked / top_k
                desired = {symbol: int((target / current[symbol]["open"] / lot).to_integral_value(rounding=ROUND_DOWN)) * lot if symbol in selected else 0 for symbol in symbols}
                signals.append(rendered({"signal_month": signal_month, "fill_month": label, "available_at": available.isoformat(), "fill_at": fill_at, "selected": selected, "scores": scores}))
                for side in ("SELL", "BUY"):
                    for symbol in symbols:
                        difference = desired[symbol] - holdings[symbol]
                        qty = -difference if side == "SELL" and difference < 0 else difference if side == "BUY" and difference > 0 else 0
                        if not qty:
                            continue
                        price = (current[symbol]["open"] * (1 + slip if side == "BUY" else 1 - slip)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)

                        def charges(quantity):
                            notional = money(price * quantity)
                            fee = money(max(minimum, notional * commission_rate)) if quantity else ZERO
                            tax = money(notional * tax_rate) if side == "SELL" else ZERO
                            return notional, fee, tax

                        if side == "BUY":
                            low, high = 0, qty // lot
                            while low < high:
                                middle = (low + high + 1) // 2
                                n, fee, tax = charges(middle * lot)
                                if n + fee <= cash:
                                    low = middle
                                else:
                                    high = middle - 1
                            qty = low * lot
                        if not qty:
                            continue
                        require(qty <= current[symbol]["volume"], "affordable fill exceeds observed volume; no partial liquidity model")
                        notional, fee, tax = charges(qty)
                        require(notional > 0, "trade rounds to zero notional")
                        before = cash
                        if side == "BUY":
                            cash -= notional + fee
                            holdings[symbol] += qty
                        else:
                            require(notional >= fee + tax, "sale proceeds cannot fund minimum fee and tax")
                            cash += notional - fee - tax
                            holdings[symbol] -= qty
                        require(cash >= 0 and holdings[symbol] >= 0 and holdings[symbol] % lot == 0, "cash/position invariant failed")
                        total_fees += fee
                        total_tax += tax
                        slippage = abs(price - current[symbol]["open"]) * qty
                        total_slippage += slippage
                        traded += notional
                        ledger.append(rendered({"month": label, "symbol": symbol, "side": side, "quantity": qty, "open": current[symbol]["open"], "fill_price": price, "notional": notional, "commission": fee, "sell_tax": tax, "slippage_cost": slippage, "cash_before": before, "cash_after": cash, "signal_month": signal_month, "fill_at": fill_at}))
            else:
                signals.append({"signal_month": signal_month, "fill_month": label, "skipped": "signal inputs not yet available at execution open"})
        wealth = cash + sum((current[symbol]["close"] * qty for symbol, qty in holdings.items()), ZERO)
        require(wealth > 0, "nonpositive portfolio wealth")
        curve.append(rendered({"month": label, "cash": cash, "holdings": dict(holdings), "wealth": wealth, "return": wealth / previous_wealth - 1, "turnover": traded / marked, "sample": "train" if month(label) <= month(config["split"]["train_end"]) else "oos"}))
        previous_wealth = wealth
    train = [row for row in curve if row["sample"] == "train"]
    oos = [row for row in curve if row["sample"] == "oos"]
    return {"parameters": {"lookback": lookback, "top_k": top_k, "execution_lag_months": lag, "cost_multiplier": cost_multiplier}, "split": config["split"], "metrics": {"full": statistics(curve, initial), "train": statistics(train, initial), "oos": statistics(oos, Decimal(train[-1]["wealth"]))}, "costs": rendered({"commissions": total_fees, "sell_taxes": total_tax, "slippage": total_slippage}), "equity_curve": curve, "ledger": ledger, "signals": signals}


def research(config, data_path):
    bars = read_bars(data_path, config)
    baseline = simulate(config, bars)
    repeated = simulate(config, bars)
    baseline_hash = digest(baseline)
    require(digest(repeated) == baseline_hash, "exact repeat-run mismatch")
    specifications = [("baseline", config["strategy"]["lookback"], config["strategy"]["top_k"], "1", 0)]
    specifications += [("sensitivity", lookback, top, "1", 0) for lookback, top in product(config["stress"]["lookbacks"], config["stress"]["top_k"])]
    specifications += [("cost", config["strategy"]["lookback"], config["strategy"]["top_k"], multiplier, 0) for multiplier in config["stress"]["cost_multipliers"]]
    specifications += [("delay", config["strategy"]["lookback"], config["strategy"]["top_k"], "1", delay) for delay in config["stress"]["extra_lag_months"]]
    trials = []
    outcomes = {}
    for sequence, (kind, lookback, top, multiplier, delay) in enumerate(specifications, 1):
        result = baseline if kind == "baseline" else simulate(config, bars, lookback, top, multiplier, delay)
        identity = digest({"sequence": sequence, "kind": kind, "parameters": result["parameters"]})[:24]
        if kind != "baseline":
            require(digest(simulate(config, bars, lookback, top, multiplier, delay)) == digest(result), "stress repeat mismatch")
        trials.append({"repeat_sha256": digest(result), "trial_id": identity, "sequence": sequence, "kind": kind, "parameters": result["parameters"], "status": "COMPLETED", "result_sha256": digest(result), "selection_use": "none; preregistered diagnostics, never optimize on OOS"})
        outcomes[identity] = result
    train_return = Decimal(baseline["metrics"]["train"]["total_return"])
    oos_return = Decimal(baseline["metrics"]["oos"]["total_return"])
    conclusion = "UNFAVORABLE" if train_return <= 0 or oos_return <= 0 else "INCONCLUSIVE"
    robustness = {"preregistered_grid": config["stress"], "split": config["split"], "selection": "fixed baseline; no parameter optimization or OOS selection", "trials": trials, "outcomes": outcomes, "repeatability": {"first_sha256": baseline_hash, "second_sha256": digest(repeated), "identical": True}, "research_conclusion": conclusion}
    return baseline, robustness
