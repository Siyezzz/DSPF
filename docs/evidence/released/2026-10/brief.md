# Tiltwise October house portfolio review

Tiltwise | Observation month: 2026-10

How did the assumed house portfolio compare with the supplied benchmark across the six size and book-to-market sleeves through October two thousand twenty-six? Both gained over the requested horizons, while the portfolio lagged. Portfolio historical realized volatility and maximum drawdown were lower over the selected window. Both hypothetical scenarios imply losses, with differing relative sensitivities.

## Findings

- **1-month trailing portfolio return ending 2026-10: 1.26429 %**. The assumed portfolio gained in October. Evidence: `horizon.1.portfolio`.
- **1-month trailing benchmark return ending 2026-10: 1.38165 %**. The benchmark earned a larger October gain. Evidence: `horizon.1.benchmark`.
- **1-month trailing portfolio minus benchmark cumulative return ending 2026-10: -0.11736 percentage points**. The negative monthly difference records portfolio underperformance. Evidence: `horizon.1.active`.
- **3-month trailing portfolio return ending 2026-10: 0.497200886806818010625 %**. The portfolio gained over the trailing three months. Evidence: `horizon.3.portfolio`.
- **3-month trailing benchmark return ending 2026-10: 0.82920396188768096 %**. The benchmark gained more over the same trailing period. Evidence: `horizon.3.benchmark`.
- **3-month trailing portfolio minus benchmark cumulative return ending 2026-10: -0.332003075080862949375 percentage points**. The difference between cumulative returns records portfolio underperformance. Evidence: `horizon.3.active`.
- **12-month trailing portfolio return ending 2026-10: 20.111021946189178617995047559815595455684661439628985227807069390461286681204567847744140625 %**. The portfolio gained over the trailing year ending in October. Evidence: `horizon.12.portfolio`.
- **12-month trailing benchmark return ending 2026-10: 20.919321137771255410142264015592271374330114452311107322527369550635539181338624 %**. The benchmark earned a larger gain over that year. Evidence: `horizon.12.benchmark`.
- **12-month trailing portfolio minus benchmark cumulative return ending 2026-10: -0.808299191582076792147216455776675918645453012682122094720300160174252500134056152255859375 percentage points**. The negative cumulative return difference records a trailing annual shortfall. Evidence: `horizon.12.active`.
- **Portfolio historical annualized realized volatility; sample ddof=1, sqrt(12), 2025-11 through 2026-10; not a forecast: 12.570394306929711784891591884569026480580670953682 %**. Historical realized volatility summarizes variability in modeled monthly portfolio returns. Evidence: `portfolio.annualized_volatility`.
- **Benchmark historical annualized realized volatility; sample ddof=1, sqrt(12), 2025-11 through 2026-10; not a forecast: 12.80437047886952756088078207179996015939671095424 %**. Benchmark realized volatility was slightly higher over the same window. Evidence: `benchmark.annualized_volatility`.
- **Portfolio maximum drawdown magnitude from initial wealth 1; 2025-11 through 2026-10: 3.80888083619025 %**. This records the portfolio's largest historical wealth drawdown magnitude. Evidence: `portfolio.max_drawdown`.
- **Benchmark maximum drawdown magnitude from initial wealth 1; 2025-11 through 2026-10: 4.030058772288 %**. The benchmark experienced a larger maximum drawdown within the window. Evidence: `benchmark.max_drawdown`.
- **Hypothetical linear small-value-pressure portfolio impact; not a forecast: -5.5 %**. Hypothetical small-value pressure produces a portfolio loss. Evidence: `scenario.small-value-pressure.portfolio`.
- **Hypothetical linear small-value-pressure benchmark impact; not a forecast: -5 %**. The same assumed shocks produce a smaller benchmark loss. Evidence: `scenario.small-value-pressure.benchmark`.
- **Hypothetical linear small-value-pressure portfolio minus benchmark impact; not a forecast: -0.5 percentage points**. The negative hypothetical impact difference indicates relative portfolio underperformance. Evidence: `scenario.small-value-pressure.active`.
- **Hypothetical linear growth-reversal portfolio impact; not a forecast: -5.35 %**. Hypothetical growth reversal also produces a portfolio loss. Evidence: `scenario.growth-reversal.portfolio`.
- **Hypothetical linear growth-reversal benchmark impact; not a forecast: -5.4 %**. The same assumed shocks produce a slightly larger benchmark loss. Evidence: `scenario.growth-reversal.benchmark`.
- **Hypothetical linear growth-reversal portfolio minus benchmark impact; not a forecast: 0.05 percentage points**. The positive hypothetical difference indicates a slight relative advantage despite absolute losses. Evidence: `scenario.growth-reversal.active`.

## Risks and limitations

- The supplied source attribution is the Kenneth R. French Data Library's value-weighted six size and book-to-market portfolios, retrieved on December twenty-first, two thousand twenty-six. Attribution and provenance have not been independently verified.
- Historical calculations cover November two thousand twenty-five through October two thousand twenty-six. Publication timing and point-in-time availability are unknown; retrieval metadata does not establish either.
- Declared percent units permit the reported horizon, risk and scenario calculations, but the normalized source does not independently verify that declaration. Returns, volatility and drawdowns use percent; active differences use percentage points; weights use decimal fractions. No requested finding is listed as unavailable.
- These are historical modeled results using supplied mandate weights and monthly rebalancing. Holdings are unverified; fees, costs, taxes and implementation constraints are excluded. Horizon active values are differences between cumulative returns.
- High and low book-to-market sleeves serve as value and growth proxies; middle exposure remains separate. Exposures do not establish market causes.
- Volatility uses historical sample variation with the sample degrees-of-freedom correction and square-root-of-twelve annualization. Drawdowns are nonnegative losses from running wealth peaks, including initial unit wealth before the window. These window-dependent measures do not establish future risk.
- Scenarios apply supplied shocks linearly at fixed weights, without compounding or probability estimates. They are hypothetical sensitivities rather than forecasts or observed returns.
- Weights are supplied mandate assumptions, not verified client holdings; fees, costs, taxes and implementation constraints are excluded.
- Portfolio and benchmark rebalance to the same specified weights each month; active returns are arithmetic portfolio minus benchmark differences.
- High/low book-to-market sleeves are value/growth proxies; middle book-to-market exposure is reported separately.
- At most 12 consecutive monthly observations enter calculations: 2025-11 through 2026-10. Future observations never enter metrics.
- The digest binds every raw source byte, including rows outside the observation window; the source is read without modification.
- Observation dates and retrieval metadata do not establish publication timing or point-in-time availability; publication timing is unknown.
- Requested percent units permit compounding, wealth risk and scenarios, subject to observation coverage; the normalized CSV does not independently verify this unit declaration. Calculated values use that assumption; unavailable lists missing metrics and their reasons.
- Percent returns, drawdowns and volatility use %; percent-unit spreads and portfolio-minus-benchmark differences use percentage points. Decimal amounts and all sleeve weights are fractions.
- Drawdown is a nonnegative loss magnitude measured from unit wealth 1 immediately before the selected window, including any first-month loss.
- Annualized volatility is historical realized sample volatility with ddof=1 times sqrt(12), using only the selected observations; it is not a forecast.
- Division-based risk metrics and square roots use 50 significant decimal digits with half-even rounding; finite weighted sums and compounded returns use sufficient precision for exact decimal arithmetic.
- Scenario shocks use the declared return units and fixed weights for hypothetical linear impacts, without compounding or probability estimates; they are not forecasts or trade instructions.

## Meeting agenda

- What documentation could corroborate the declared return units and establish publication timing for the supplied observations?
- How sensitive are the relative horizon results and scenario losses to a longer historical window or alternative mandate assumptions?

## Evidence and acceptance

Source: Kenneth R. French Data Library: six size and book-to-market portfolios, value weighted
Source URL: https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
Evidence SHA-256: `505d9228295c9073af2b4c35613fb160e4a17056163a9d77ce7de615722b1798`
Candidate SHA-256: `ea9cf070df588eceb87f3e50006d5d7ae865ed5f4f936d58b6deda27e7f3be25`
Two clean rounds of independent evidence and controls review. Research only; no trade execution.
