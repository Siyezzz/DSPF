# Tiltwise house portfolio review for September twenty twenty-six

Tiltwise | Observation month: 2026-09

This review examines the supplied house portfolio against its benchmark across the trailing month, quarter and year, historical risk and hypothetical scenarios. Both declined over September and the trailing quarter and gained over the trailing year; the portfolio lagged at each horizon. The assumed portfolio has greater small and value exposure, with lower historical realized volatility and maximum drawdown over the selected window. The supplied small value pressure scenario produces a greater portfolio loss than benchmark, while growth reversal produces a smaller portfolio loss. Calculations depend on the declared percent units.

## Findings

- **1-month trailing portfolio return ending 2026-09: -2.990975 %**. The reconstructed portfolio declined during September under the supplied monthly rebalancing assumption. Evidence: `horizon.1.portfolio`.
- **1-month trailing benchmark return ending 2026-09: -2.92576 %**. The supplied benchmark also declined during September under the same rebalancing convention. Evidence: `horizon.1.benchmark`.
- **1-month trailing portfolio minus benchmark cumulative return ending 2026-09: -0.065215 percentage points**. The portfolio lagged the benchmark during September; this signed difference is measured in percentage points. Evidence: `horizon.1.active`.
- **3-month trailing portfolio return ending 2026-09: -0.8778087470401706996875 %**. The portfolio's compounded return over the trailing quarter was negative. Evidence: `horizon.3.portfolio`.
- **3-month trailing benchmark return ending 2026-09: -0.483931332980760832 %**. The benchmark's compounded return over the trailing quarter was also negative. Evidence: `horizon.3.benchmark`.
- **3-month trailing portfolio minus benchmark cumulative return ending 2026-09: -0.3938774140594098676875 percentage points**. The portfolio lagged over the trailing quarter; this subtracts benchmark cumulative return from portfolio cumulative return. Evidence: `horizon.3.active`.
- **12-month trailing portfolio return ending 2026-09: 20.3063097342962232367205607155932722528438693013809188489565614269905755207908319303076171875 %**. The portfolio's compounded return over the trailing year remained positive despite the September decline. Evidence: `horizon.12.portfolio`.
- **12-month trailing benchmark return ending 2026-09: 21.2341857270451549147934849838589764804327415738293072060573180204786742653353984 %**. The benchmark's compounded return over the trailing year was positive and exceeded the portfolio's. Evidence: `horizon.12.benchmark`.
- **12-month trailing portfolio minus benchmark cumulative return ending 2026-09: -0.9278759927489316780729242682657042275888722724483883571007565934880987445445664696923828125 percentage points**. The portfolio lagged over the trailing year; the signed gap is between cumulative returns. Evidence: `horizon.12.active`.
- **Assumed portfolio small sleeve weight: 0.4 decimal**. The assumed portfolio allocated a greater fraction to small sleeves than the supplied benchmark. Evidence: `portfolio.small_exposure`.
- **Assumed benchmark small sleeve weight: 0.3 decimal**. The assumed benchmark had a lower small sleeve weight than the portfolio. Evidence: `benchmark.small_exposure`.
- **Assumed portfolio value sleeve weight: 0.35 decimal**. The assumed portfolio had greater high book-to-market exposure than the benchmark; this is a value proxy. Evidence: `portfolio.value_exposure`.
- **Assumed benchmark value sleeve weight: 0.3 decimal**. The benchmark had less high book-to-market exposure than the portfolio under the supplied weights. Evidence: `benchmark.value_exposure`.
- **Portfolio historical annualized realized volatility; sample ddof=1, sqrt(12), 2025-10 through 2026-09; not a forecast: 12.566717047910451851616075286639938056315532441033 %**. Portfolio historical annualized realized volatility was below the benchmark over the selected monthly observations. Evidence: `portfolio.annualized_volatility`.
- **Benchmark historical annualized realized volatility; sample ddof=1, sqrt(12), 2025-10 through 2026-09; not a forecast: 12.80092039450679499459369729260167658894214656352 %**. Benchmark historical annualized realized volatility was higher than the portfolio's over the same selected window. Evidence: `benchmark.annualized_volatility`.
- **Portfolio maximum drawdown magnitude from initial wealth 1; 2025-10 through 2026-09: 3.80888083619025 %**. The portfolio's maximum observed wealth loss magnitude was smaller than the benchmark's within the selected window. Evidence: `portfolio.max_drawdown`.
- **Benchmark maximum drawdown magnitude from initial wealth 1; 2025-10 through 2026-09: 4.030058772288 %**. The benchmark had a larger maximum observed wealth loss magnitude under the same initial wealth convention. Evidence: `benchmark.max_drawdown`.
- **Hypothetical linear small-value-pressure portfolio impact; not a forecast: -5.5 %**. Under the supplied small value pressure shocks, the portfolio incurs a hypothetical linear loss at fixed weights. Evidence: `scenario.small-value-pressure.portfolio`.
- **Hypothetical linear small-value-pressure benchmark impact; not a forecast: -5 %**. The same hypothetical small value pressure shocks also produce a benchmark loss. Evidence: `scenario.small-value-pressure.benchmark`.
- **Hypothetical linear small-value-pressure portfolio minus benchmark impact; not a forecast: -0.5 percentage points**. The negative hypothetical impact difference indicates a greater portfolio loss than the benchmark under small value pressure. Evidence: `scenario.small-value-pressure.active`.
- **Hypothetical linear growth-reversal portfolio impact; not a forecast: -5.35 %**. Under the supplied growth reversal shocks, the portfolio also incurs a hypothetical linear loss at fixed weights. Evidence: `scenario.growth-reversal.portfolio`.
- **Hypothetical linear growth-reversal benchmark impact; not a forecast: -5.4 %**. The growth reversal assumptions produce a larger hypothetical benchmark loss than portfolio loss. Evidence: `scenario.growth-reversal.benchmark`.
- **Hypothetical linear growth-reversal portfolio minus benchmark impact; not a forecast: 0.05 percentage points**. The positive hypothetical impact difference means the portfolio loses less than the benchmark under growth reversal; both still lose. Evidence: `scenario.growth-reversal.active`.

## Risks and limitations

- Supplied source attribution is Kenneth R. French Data Library: six size and book-to-market portfolios, value weighted, at https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, retrieved December twenty-first, twenty twenty-six. Attribution, retrieval metadata and recorded source and evidence digests have not been independently verified here.
- The selected observations span October twenty twenty-five through September twenty twenty-six. Publication timing and availability at historical decision dates are unknown. Retrieval metadata does not establish them, and the short window limits conclusions about persistence and longer-run risk.
- Percent return units are declared and are not independently verified by the normalized source. All requested horizons, historical risk measures and scenarios are present under that declaration. Returns, volatility and drawdowns use percent; active differences use percentage points; sleeve weights are fractions.
- Weights are supplied mandate assumptions rather than verified holdings. Both series reconstruct the specified six sleeves with monthly rebalancing, excluding fees, costs, taxes and implementation constraints. They do not establish live investment performance.
- High and low book-to-market sleeves are value and growth proxies, with middle exposure distinct. Exposure comparisons do not establish complete return attribution or market causes. Trailing active figures subtract compounded benchmark returns from compounded portfolio returns rather than compounding monthly active differences.
- Volatility is historical realized sample volatility annualized by the square root of twelve. Maximum drawdown is a nonnegative wealth loss magnitude measured from running peaks, including initial unit wealth immediately before the window and any first-month loss. These estimates neither forecast nor bound future risk.
- Scenario impacts apply the supplied hypothetical sleeve shocks linearly at fixed weights, without compounding or probability estimates. Relative outcomes depend on those assumptions and are not forecasts.
- Weights are supplied mandate assumptions, not verified client holdings; fees, costs, taxes and implementation constraints are excluded.
- Portfolio and benchmark rebalance to the same specified weights each month; active returns are arithmetic portfolio minus benchmark differences.
- High/low book-to-market sleeves are value/growth proxies; middle book-to-market exposure is reported separately.
- At most 12 consecutive monthly observations enter calculations: 2025-10 through 2026-09. Future observations never enter metrics.
- The digest binds every raw source byte, including rows outside the observation window; the source is read without modification.
- Observation dates and retrieval metadata do not establish publication timing or point-in-time availability; publication timing is unknown.
- Requested percent units permit compounding, wealth risk and scenarios, subject to observation coverage; the normalized CSV does not independently verify this unit declaration. Calculated values use that assumption; unavailable lists missing metrics and their reasons.
- Percent returns, drawdowns and volatility use %; percent-unit spreads and portfolio-minus-benchmark differences use percentage points. Decimal amounts and all sleeve weights are fractions.
- Drawdown is a nonnegative loss magnitude measured from unit wealth 1 immediately before the selected window, including any first-month loss.
- Annualized volatility is historical realized sample volatility with ddof=1 times sqrt(12), using only the selected observations; it is not a forecast.
- Division-based risk metrics and square roots use 50 significant decimal digits with half-even rounding; finite weighted sums and compounded returns use sufficient precision for exact decimal arithmetic.
- Scenario shocks use the declared return units and fixed weights for hypothetical linear impacts, without compounding or probability estimates; they are not forecasts or trade instructions.

## Meeting agenda

- What additional source documentation would independently confirm return units and publication timing for the selected observation window?
- How should the research desk assess the assumed small and value exposures alongside weaker relative returns, lower historical risk estimates and contrasting hypothetical scenario sensitivities?

## Evidence and acceptance

Source: Kenneth R. French Data Library: six size and book-to-market portfolios, value weighted
Source URL: https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
Evidence SHA-256: `5cb5d0d5424aa06ede1b091c022a77086131e594ff790dbbb0fe926c58dd50e2`
Candidate SHA-256: `0d8d6dee1b23b26919338a0203605c06bcedc555cab2e9769c8d7b2e7e8703d3`
Two clean rounds of independent evidence and controls review. Research only; no trade execution.
