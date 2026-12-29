from decimal import Decimal
from pathlib import Path

from .backtest import research
from .common import atomic, atomic_bytes, digest, inside, load, require, sha
from .config import read_config


BUNDLE_FILES = ("config.json", "strategy.py", "baseline.json", "robustness.json", "trials.json", "research-report.md", "claims.json")


def display(metric, value):
    if value is None:
        return "n/a"
    if metric in ("total_return", "maximum_drawdown", "monthly_sample_volatility"):
        return f"{Decimal(value):.2%}"
    return f"{Decimal(value):,.2f}"


def report(config, baseline, robustness, resolutions=()):
    claims = []
    lines = ["# Independent synthetic strategy demonstration" if config["mandate"]["data_kind"] == "synthetic" else "# User-supplied strategy research", "", config["mandate"]["title"], "", "## Scope and provenance", "", config["mandate"]["hypothesis"], "", config["data"]["provenance"], "", f"Input SHA-256: `{config['data']['sha256']}`. Currency: {config['data']['currency']}. Calendar: {config['data']['calendar']} (not an exchange calendar).", "", f"Frozen train end {config['split']['train_end']}; OOS begins {config['split']['oos_start']}. Baseline parameters are fixed before inspection. No optimization or OOS selection is implemented.", "", "## Computed evidence", ""]
    params = config["strategy"]
    months = baseline["equity_curve"]
    lines += [f"{months[0]['month']} to {months[-1]['month']}. Start with {params['initial_cash']} {config['data']['currency']}; rank trailing {params['lookback']}-month close returns and target equal weights in the top {params['top_k']}. Fill at the open {params['execution_lag_months']} month(s) after the signal bar, only after input availability. Round down to lots of {config['data']['lot_size']}; sell before buying, with alphabetical priority when cash binds.", "", f"Baseline costs: commission {params['commission_rate']} of notional (minimum {params['minimum_commission']}), sell tax {params['sell_tax_rate']} of sales and adverse slippage {params['slippage_bps']} bp per side. Commission and tax are cash debits; slippage is embedded in fill prices. See `baseline.json#/costs` and `baseline.json#/ledger`.", "", "| Sample | Metric | Value | Evidence in baseline.json |", "| --- | --- | ---: | --- |"]
    for sample in ("train", "oos", "full"):
        for metric in ("ending_wealth", "total_return", "maximum_drawdown", "monthly_sample_volatility", "annualized_sharpe_zero_rf", "turnover_sum"):
            value = baseline["metrics"][sample][metric]
            pointer = f"/metrics/{sample}/{metric}"
            token = f"| {sample} | {metric.replace('_', ' ')} | {display(metric, value)} | `{pointer}` |"
            lines.append(token)
            claims.append({"artifact": "baseline.json", "pointer": pointer, "value": value, "report_token": token})
    lines += ["", "## Trials and robustness", "", "All preregistered trials, including unfavorable ones, appear below; exact full results and specifications are in robustness.json and trials.json. These are diagnostic calculations, not evidence of improved model behavior.", ""]
    for trial in robustness["trials"]:
        trial_id = trial["trial_id"]
        pointer = f"/outcomes/{trial_id}/metrics/oos/total_return"
        value = robustness["outcomes"][trial_id]["metrics"]["oos"]["total_return"]
        p = trial["parameters"]
        token = f"- {trial['kind']} (`{trial_id}`): lookback {p['lookback']}, top {p['top_k']}, costs x{p['cost_multiplier']}, lag {p['execution_lag_months']} month(s). OOS return **{display('total_return', value)}**."
        lines.append(token)
        claims.append({"artifact": "robustness.json", "pointer": pointer, "value": value, "report_token": token})
    lines += ["", "## Review repairs", ""]
    lines += [f"- `{item['id']}`: {item['resolution']}" for item in resolutions] or ["No earlier revision requests for this candidate."]
    lines += ["", f"Exact repeat SHA-256: `{robustness['repeatability']['first_sha256']}` and `{robustness['repeatability']['second_sha256']}`.", "", "## Conclusion", "", robustness["research_conclusion"], "", "Neither positive sample returns nor sensitivity results establish investment merit. A nonpositive train or OOS return is unfavorable; otherwise this limited test is inconclusive. Unfavorable or inconclusive research can complete the workflow after independent reviews; no live execution is authorized.", "", "## Assumptions and limitations", "", config["data"]["adjustment_caveat"], "", "Adjusted OHLC may embed hindsight revisions. Point-in-time input availability is declared, not independently verified. The balanced supplied universe omits delisting/survivorship effects. Turnover is traded gross notional divided by pre-trade open wealth, summed over months. The first calendar day at 09:30 UTC is a simulated open, not a trading calendar. Sizing at that open assumes immediate fills. Month-end volume is an after-the-fact feasibility check, not proof of open liquidity. There is no intramonth execution model. Sharpe uses sample monthly standard deviation, annualization by square root of twelve and zero risk-free rate. Wealth is not liquidated at the final bar; costs apply to executed trades only. Training metrics include warm-up cash months; OOS inherits training-end holdings and wealth. Parameter diagnostics disclose all computations and are not a selected strategy."]
    lines += ["", *[f"- {item}" for item in config["mandate"]["limitations"]], ""]
    return "\n".join(lines), claims


def produce(config_path, output, resolutions=()):
    require(isinstance(resolutions, (list, tuple)), "resolutions must be an array")
    require(all(isinstance(item, dict) and set(item) == {"id", "resolution"} and all(isinstance(item[key], str) and item[key].strip() for key in item) for item in resolutions), "resolutions require nonempty id and resolution")
    require(len({item["id"] for item in resolutions}) == len(resolutions), "duplicate resolution ID")
    config, data = read_config(config_path)
    baseline, robustness = research(config, data)
    output = Path(output).resolve()
    require(not output.exists() or not any(output.iterdir()), "numerical output directory must be new or empty")
    output.mkdir(parents=True, exist_ok=True)
    atomic(output / "config.json", config)
    atomic_bytes(output / "strategy.py", (Path(__file__).parent / "strategy.py").read_bytes())
    atomic(output / "baseline.json", baseline)
    atomic(output / "robustness.json", robustness)
    atomic(output / "trials.json", robustness["trials"])
    prose, claims = report(config, baseline, robustness, resolutions)
    atomic_bytes(output / "research-report.md", prose.encode("utf-8"))
    atomic(output / "claims.json", claims)
    files = {name: sha(output / name) for name in BUNDLE_FILES}
    atomic(output / "bundle.json", {"schema_version": 1, "files": files, "bundle_sha256": digest(files)})
    return {"output": str(output), "files": files, "research_conclusion": robustness["research_conclusion"], "trials": len(robustness["trials"])}


def verify_bundle(bundle, original_config, resolutions=()):
    bundle = Path(bundle)
    for name in (*BUNDLE_FILES, "bundle.json"):
        inside(bundle, name)
    manifest = load(bundle / "bundle.json")
    files = {name: sha(bundle / name) for name in BUNDLE_FILES}
    require(manifest == {"schema_version": 1, "files": files, "bundle_sha256": digest(files)}, "candidate file manifest differs")
    config, data = read_config(original_config)
    require(load(bundle / "config.json") == config, "candidate changes frozen research configuration")
    require((bundle / "strategy.py").read_bytes() == (Path(__file__).parent / "strategy.py").read_bytes(), "strategy reference is not bound executable implementation")
    baseline, robustness = research(config, data)
    require(load(bundle / "baseline.json") == baseline and load(bundle / "robustness.json") == robustness, "deterministic numerical reproduction failed")
    require(load(bundle / "trials.json") == robustness["trials"], "trial history omitted or changed")
    prose, claims = report(config, baseline, robustness, resolutions)
    require(load(bundle / "claims.json") == claims, "report claim coverage differs")
    require((bundle / "research-report.md").read_text(encoding="utf-8") == prose, "report differs from evidence-linked canonical report; revisions require a new supported report producer")
    return {"files": files, "bundle_sha256": digest(files), "trials": robustness["trials"], "research_conclusion": robustness["research_conclusion"], "repeatability": robustness["repeatability"]}
