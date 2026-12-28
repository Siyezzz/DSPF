# QT | Tiltwise strategy research

QT tests a declared, long-only monthly momentum rule on a balanced panel. This is a research service, not a broker, recommendation or order generator. The monthly portfolio briefs in the parent repository are separate products. The bundled two-symbol example uses **invented** adjusted prices and volumes, January 2023 to June 2024. Its sample is too small to establish performance.

## Reproduce the numbers without a model

Run from this directory with Python 3.14. Use an unused project path outside the plugin; the copier refuses to replace inputs. In PowerShell:

```powershell
$client = Join-Path $env:TEMP ('qt-' + [guid]::NewGuid())
py -3.14 -B .\scripts\demo.py --project $client
py -3.14 -B .\scripts\numerical.py --config "$client\qt-config.json" --output "$client\calculation"
py -3.14 -B .\scripts\check.py --pattern test_numerical.py
```

The [template](examples/synthetic-config.template.json) declares fixed policy, periods and costs. The demo pins [the input](examples/synthetic-bars.csv) by SHA-256. For a different local panel supply the same ordered schema, actual source, currency, availability, adjustment caveats and digest. Prices must be adjusted consistently; timestamps include an offset. Unsupported calendars, gaps, duplicate bars and unavailable sample boundaries are rejected. Use the original config alongside its raw panel for replay; relative data paths remain relative to that original config.

The strategy ranks trailing close returns, breaks ties by symbol and fills only at a later simulated UTC open. Cash is rounded to cents for notional, commissions and sell tax. Slippage changes the fill itself. Positions round down to lots. Warm-up cash months count in training; the next month starts OOS with carried wealth. Monthly volume is a retrospective feasibility check, not opening liquidity. The report links rounded figures to exact entries. The grid records the baseline, six sensitivity rows (including the baseline parameters), two cost and two lag stresses. All are repeated, never selected using OOS. The numerical directory alone is **not** a reviewed delivery.
