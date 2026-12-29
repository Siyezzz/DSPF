# Independent synthetic strategy demonstration

Independent synthetic monthly momentum demonstration

## Scope and provenance

Preregistered lagged monthly momentum is evaluated net of declared costs with a frozen split.

QT independently constructed synthetic two-asset, eighteen-month fixture, 2023-01 through 2024-06; invented currency prices and share volume.

Input SHA-256: `3a8fdaab3c0235517952b00978e22b0ed5912e280e4ffb45a78f038ed1f90942`. Currency: SYNTHETIC-USD. Calendar: synthetic-month-boundaries (not an exchange calendar).

Frozen train end 2023-12; OOS begins 2024-01. Baseline parameters are fixed before inspection. No optimization or OOS selection is implemented.

## Computed evidence

2023-01 to 2024-06. Start with 10000.00 SYNTHETIC-USD; rank trailing 2-month close returns and target equal weights in the top 1. Fill at the open 1 month(s) after the signal bar, only after input availability. Round down to lots of 10; sell before buying, with alphabetical priority when cash binds.

Baseline costs: commission 0.001 of notional (minimum 1.00), sell tax 0.001 of sales and adverse slippage 10 bp per side. Commission and tax are cash debits; slippage is embedded in fill prices. See `baseline.json#/costs` and `baseline.json#/ledger`.

| Sample | Metric | Value | Evidence in baseline.json |
| --- | --- | ---: | --- |
| train | ending wealth | 12,249.06 | `/metrics/train/ending_wealth` |
| train | total return | 22.49% | `/metrics/train/total_return` |
| train | maximum drawdown | -7.68% | `/metrics/train/maximum_drawdown` |
| train | monthly sample volatility | 6.00% | `/metrics/train/monthly_sample_volatility` |
| train | annualized sharpe zero rf | 1.08 | `/metrics/train/annualized_sharpe_zero_rf` |
| train | turnover sum | 4.96 | `/metrics/train/turnover_sum` |
| oos | ending wealth | 15,854.58 | `/metrics/oos/ending_wealth` |
| oos | total return | 29.44% | `/metrics/oos/total_return` |
| oos | maximum drawdown | -4.35% | `/metrics/oos/maximum_drawdown` |
| oos | monthly sample volatility | 4.59% | `/metrics/oos/monthly_sample_volatility` |
| oos | annualized sharpe zero rf | 3.38 | `/metrics/oos/annualized_sharpe_zero_rf` |
| oos | turnover sum | 3.98 | `/metrics/oos/turnover_sum` |
| full | ending wealth | 15,854.58 | `/metrics/full/ending_wealth` |
| full | total return | 58.55% | `/metrics/full/total_return` |
| full | maximum drawdown | -7.68% | `/metrics/full/maximum_drawdown` |
| full | monthly sample volatility | 5.58% | `/metrics/full/monthly_sample_volatility` |
| full | annualized sharpe zero rf | 1.70 | `/metrics/full/annualized_sharpe_zero_rf` |
| full | turnover sum | 8.93 | `/metrics/full/turnover_sum` |

## Trials and robustness

All preregistered trials, including unfavorable ones, appear below; exact full results and specifications are in robustness.json and trials.json. These are diagnostic calculations, not evidence of improved model behavior.

- baseline (`80bd66a95fef1e6bd799f643`): lookback 2, top 1, costs x1, lag 1 month(s). OOS return **29.44%**.
- sensitivity (`d266cf0ceaacd3fc07252a34`): lookback 1, top 1, costs x1, lag 1 month(s). OOS return **29.55%**.
- sensitivity (`8d8143a817a2141dfc3cdd71`): lookback 1, top 2, costs x1, lag 1 month(s). OOS return **8.13%**.
- sensitivity (`9045f0019e2a02aa7cb5f82f`): lookback 2, top 1, costs x1, lag 1 month(s). OOS return **29.44%**.
- sensitivity (`5d9a817be9b1bace452e1281`): lookback 2, top 2, costs x1, lag 1 month(s). OOS return **8.21%**.
- sensitivity (`942d09ba61e2cae53b407104`): lookback 3, top 1, costs x1, lag 1 month(s). OOS return **0.73%**.
- sensitivity (`8eb1a6fe8ab0e8e2b00ecdf9`): lookback 3, top 2, costs x1, lag 1 month(s). OOS return **8.31%**.
- cost (`9c893e22e59d76a5ad0a002a`): lookback 2, top 1, costs x2, lag 1 month(s). OOS return **28.20%**.
- cost (`fceadf60116ebd2892850775`): lookback 2, top 1, costs x3, lag 1 month(s). OOS return **26.99%**.
- delay (`097c52bcc608e19bd63b95e4`): lookback 2, top 1, costs x1, lag 2 month(s). OOS return **0.73%**.
- delay (`f86bc30c568c2fb5e494a5d9`): lookback 2, top 1, costs x1, lag 3 month(s). OOS return **-21.67%**.

## Review repairs

No earlier revision requests for this candidate.

Exact repeat SHA-256: `03e4543f73963ca2686a39927c670d7170f1490329b335111d43eb7b29152f7c` and `03e4543f73963ca2686a39927c670d7170f1490329b335111d43eb7b29152f7c`.

## Conclusion

INCONCLUSIVE

Neither positive sample returns nor sensitivity results establish investment merit. A nonpositive train or OOS return is unfavorable; otherwise this limited test is inconclusive. Unfavorable or inconclusive research can complete the workflow after independent reviews; no live execution is authorized.

## Assumptions and limitations

Artificial adjusted OHLC have no corporate actions; adjusted real histories may include retrospective changes and require point-in-time audit.

Adjusted OHLC may embed hindsight revisions. Point-in-time input availability is declared, not independently verified. The balanced supplied universe omits delisting/survivorship effects. Turnover is traded gross notional divided by pre-trade open wealth, summed over months. The first calendar day at 09:30 UTC is a simulated open, not a trading calendar. Sizing at that open assumes immediate fills. Month-end volume is an after-the-fact feasibility check, not proof of open liquidity. There is no intramonth execution model. Sharpe uses sample monthly standard deviation, annualization by square root of twelve and zero risk-free rate. Wealth is not liquidated at the final bar; costs apply to executed trades only. Training metrics include warm-up cash months; OOS inherits training-end holdings and wealth. Parameter diagnostics disclose all computations and are not a selected strategy.

- The independently constructed bars are not market observations. The two-asset universe and short sample cannot establish predictive power.
- This demonstration does not replace the Tiltwise portfolio-review product.
