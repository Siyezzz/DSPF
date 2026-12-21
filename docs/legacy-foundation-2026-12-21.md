# Legacy foundation record — 2026-12-21

This dated record preserves previously documented evidence for the StyleScope monthly calculator, the predecessor to Tiltwise. It is retained for continuity. The documentation migration did not rerun these checks, and they do not validate new analytics, a controller, a model team, or a customer release. Original commits and earlier documentation remain in repository history.

## Preserved calculation

The implementation is `src/style_snapshot.py`. For each size group $s$ and month $t$, it computes the high-minus-low book-to-market spread and its change from the immediately preceding calendar month:

$$
V_{s,t} = R_{s,\mathrm{HiBM},t} - R_{s,\mathrm{LoBM},t},\qquad
\Delta V_{s,t} = V_{s,t} - V_{s,t-1}.
$$

These are standard differences, not a novel financial method or a replication of a published factor portfolio. A positive change can describe a spread that remains negative. Decimal values remain in original source units. Undeclared units cannot be relabelled as percentages or compounded.

## Previously recorded execution

The prior record states execution on 2026-12-21 using Python 3.14.3 on Windows, with standard-library Python and no model calls. It records these commands from the repository root:

```powershell
python -m unittest discover -s tests -v
python .\src\style_snapshot.py .\tests\fixtures\portfolios.csv 2020-02
```

| Check | Previously recorded result | Scope |
| --- | --- | --- |
| Focused unittest suite | Passed, 14 tests | Both months/size groups, exact decimal arithmetic, negative but improving spread, January rollover, immediate prior month |
| Input rejection | Passed | Missing/duplicate/blank headers, duplicate dates, malformed rows, invalid dates and selected values, invalid encoding |
| CSV provenance | Passed | Byte-order mark, reordered/additional columns, multiline extra field, blank records, physical starting line numbers, unchanged raw input |
| Observation cutoff | Passed | Future extreme values excluded from selected metrics; structural/date validation still applies to the file |
| CLI contract | Passed | Repeated valid invocation produced identical JSON; invalid invocation returned nonzero, explanatory stderr and empty stdout |
| Saved synthetic packet | Passed | Fresh calculation compared with [saved output](../examples/synthetic-2020-02.json) |
| Source identity | Passed | Exact-byte source digest; later-row changes affect file identity without changing selected metrics |
| Syntax and editor diagnostics | Passed | No syntax errors or reported diagnostics in implementation/tests |
| Code style check | Passed | No comments/docstrings found in the implementation or tests |
| External historical-input comparison | Passed | Independent CSV parsing and decimal subtraction compared source rows and output |
| Fresh local checkout | Passed, 14 tests | Separate non-shallow local clone, matching fixture/packet and clean working tree |

The prior execution used the standard-library runner because editor test discovery did not find the test file. It did not claim editor discovery as a passing check. The later documentation reviews did not rerun the financial suite.

## Synthetic evidence identity

The [synthetic fixture](../tests/fixtures/portfolios.csv) is constructed data, not observed market performance. Its small-company spread moves from `-3` to `-1`, an increase of `2`; the big-company spread moves from `1` to `-2`, a decrease of `3`.

The previously recorded exact-byte SHA-256 is `eb071e883a22e8b39e4ea083c0737b508a68a7a3ecb04390af5b466a623e36b5`. LF line endings were deliberately preserved for this fixture, and its packet regenerated after a line-ending mismatch was found. This describes the recorded fixture, not a fresh digest check during this documentation revision. The external raw input was not modified.

## External historical-input comparison

A prior local replay used an unchanged file named `six_Portfolios.csv`, with recorded SHA-256 `f5369a1cda2ea6311db214f7320d121bb3d4404be518a0aae7a1cdd818a6618e`. That input is outside the repository and is not republished here. Units, publication times, revision history and redistribution permission were not established.

A separate calculation used `csv.DictReader` and `Decimal` directly, without the implementation's parsing or subtraction helpers. The recorded comparison covered both months, both size groups, source line numbers and spread changes, and checked that raw input bytes were unchanged.

| Month | Physical CSV line | Small low BM | Small high BM | Small spread | Big low BM | Big high BM | Big spread |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2018-08 | 663 | 5.7191 | 2.2799 | -3.4392 | 5.3229 | 0.8061 | -4.5168 |
| 2018-09 | 664 | -1.7772 | -2.8277 | -1.0505 | 0.6155 | -1.7224 | -2.3379 |

The small spread increased by `2.3887` and the big spread by `2.1789`. Both remained negative in September. These are selected historical calculations in source units, not forecasts, real-time availability claims, or percentage-labelled investment results. They cannot be reproduced from the public repository alone because the external raw input is absent.

## Other retained history and limitations

Earlier documentation records whitespace/link checks and a separate local checkout. Those results apply to the earlier document versions and local layout, not the current files. The earlier local prototype and unrelated upstream scaffold histories were inspected separately; later work uses the existing `final-project` branch without asserting those histories were merged. No fresh push or remote-commit equality is established by this record.

The foundation had no model delegation, independent agent reviews, durable research controller, update/recovery run, owner-approved research delivery, evaluated reusable improvement, or validated portable service package. Their current status belongs in the [verification register](verification.md), not in this historical record.
