# Financial Foundation Verification

## Scope and execution

Executed on 2026-12-21 using Python 3.14.3 on Windows, with no third-party Python packages or model calls. This record covers stages 0-2 of the [build contract](plans/task.md). It is not evidence of an implemented agent team or a completed final project.

Provenance review found that the spread formula overlaps the separate pandas notebook. StyleScope itself does not appear in Lectures 1-3. The owner clarified that reusing this elementary calculation is acceptable and selected StyleScope with a more ambitious research scope; the earlier rejection of the product was too strong. These checks verify the calculator, not the broader proposed service. See the [lecture application audit](lecture-application-audit.md) for the corrected distinction. Documentation-only changes do not represent a fresh execution of the financial tests.

Run from the project root in PowerShell:

```powershell
python -m unittest discover -s tests -v
python .\src\style_snapshot.py .\tests\fixtures\portfolios.csv 2020-02
```

VS Code's test controller did not discover this test file, so execution used the documented standard-library unittest command instead. Editor discovery was not treated as a passing test result.

## Executed checks

| Check | Result | Evidence |
| --- | --- | --- |
| Focused unittest suite | PASS: 14 tests | Both months and size groups; exact decimal arithmetic beyond default precision; negative-but-improving spread; January rollover; immediate-prior-month requirement |
| Input validation | PASS | Missing, duplicate, or blank headers; duplicate dates including outside the selected period; malformed rows; invalid dates and selected values; invalid encoding |
| CSV provenance | PASS | BOM, reordered and extra columns, multiline extra field, blank records, physical starting line numbers, raw input unchanged |
| Observation cutoff | PASS | Extreme future values do not enter the calculation; future values are not financially validated; structural/date errors anywhere are still rejected |
| CLI contract | PASS | Two successful executions produce identical JSON; invalid invocations exit nonzero with explanatory stderr and empty stdout |
| Saved synthetic output | PASS | The CLI generated [the saved packet](../examples/synthetic-2020-02.json); the suite compares it with a fresh calculation |
| Source identity | PASS | Packet digest equals SHA-256 of the exact input bytes; changing later rows changes the digest without changing selected metrics |
| Python syntax and editor diagnostics | PASS | Pylance reported no syntax errors and no diagnostics in the implementation or test file |
| No-code-comments rule | PASS | Python token and syntax-tree inspection found no comments or docstrings in implementation or tests |
| Local course-data replay | PASS | CLI output matched separate CSV parsing and decimal recomputation of the selected source rows |
| Fresh local Git checkout | PASS: 14 tests | A separate, non-shallow clone of the committed project passed the documented suite; fixture bytes and the saved packet matched, with a clean working tree |

The synthetic fixture's exact-byte SHA-256 is `eb071e883a22e8b39e4ea083c0737b508a68a7a3ecb04390af5b466a623e36b5`, also recorded in the [synthetic packet](../examples/synthetic-2020-02.json). The synthetic fixture uses LF line endings, enforced by [Git attributes](../.gitattributes), to preserve its digest across checkouts. A staged-file check exposed a CRLF/LF mismatch during development; the newly constructed fixture was formatted to LF and its packet regenerated. The course input was not changed. The fixture is constructed test data, not observed market performance.

## Independent course-data check

Executed locally:

```powershell
python .\src\style_snapshot.py ..\six_Portfolios.csv 2018-09
```

Source: the unchanged course file `six_Portfolios.csv`, SHA-256 `f5369a1cda2ea6311db214f7320d121bb3d4404be518a0aae7a1cdd818a6618e`.

A separate check read the input with `csv.DictReader`, selected August and September 2018, and computed high-minus-low spreads with `Decimal` directly, without using the calculator's parsing or subtraction helpers. It compared both months, both size groups, line numbers, and spread changes with the produced packet. It also verified the input bytes were unchanged.

| Month | Physical CSV line | Small low BM | Small high BM | Small spread | Big low BM | Big high BM | Big spread |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2018-08 | 663 | 5.7191 | 2.2799 | -3.4392 | 5.3229 | 0.8061 | -4.5168 |
| 2018-09 | 664 | -1.7772 | -2.8277 | -1.0505 | 0.6155 | -1.7224 | -2.3379 |

Small spread change: `-1.0505 - (-3.4392) = 2.3887`.

Big spread change: `-2.3379 - (-4.5168) = 2.1789`.

Both spreads increased but remained negative: high book-to-market portfolios still underperformed their low book-to-market counterparts in September. This is a historical two-month comparison in original source units, not a forecast, percentage-labelled result, or proof of point-in-time data availability.

The course input remains outside this repository. A reviewer can reproduce the synthetic checks offline, but cannot reproduce this course-data check from this repository alone until an appropriately documented, redistributable input is supplied.

## Lecture audit and publication checks

The documentation-only audit was checked separately from the financial program:

- PASS: exactly 154 unique page rows, covering Lecture 1 pages 1-40 and Lectures 2 and 3 pages 1-57 without missing or duplicate page identifiers.
- PASS: all 35 relative Markdown links across the six changed documentation files resolved in the local course layout. The two provenance links outside this repository are local course references; they are not included in a remote checkout.
- PASS: `git diff --check` reported no whitespace errors. The staged diff is inspected again before committing.
- PASS: existing SSH authentication identified Siyezzz, and a full fetch retrieved the two existing remote branches. Local prototype history and upstream scaffold history have no common ancestor; a separate `final-project` publication branch preserves both.

This audit does not rerun the unchanged financial suite or prove any proposed agent behavior. A push is complete only after the remote branch's object ID matches the local commit, as required by the [Git workflow](git-workflow.md).

### Subsequent provenance clarification

The owner clarified that a shared elementary calculation does not disqualify StyleScope if the service itself is not a lecture example. The overview, task brief, engineering rules, audit, and opening caveat above were corrected accordingly; the wider analytics remain proposed.

- PASS: the previously reviewed 154 lecture pages identify no StyleScope product example; the saved page extracts contain no StyleScope name match. This is not a market-novelty assessment.
- PASS: direct notebook inspection locates the overlapping small high-minus-low exercise in cell 64, exercises 6-7, rather than a lecture PDF page.
- PASS: the corrected audit retains all 154 unique page identifiers. All 35 relative Markdown links across the five corrected project documents resolve in the local course layout; the same two external provenance links remain nonportable.
- PASS: diff whitespace checks and VS Code diagnostics for the five corrected project documents reported no errors. No financial code changed and the financial tests were not rerun for this clarification.

## Not checked or not implemented

- Other Python versions and operating systems.
- Source units, publication times, revision history, and redistribution permission for the course data.
- Actual GPT delegation, agent permissions, independent model review, report quality, and human-approved delivery.
- Persistent controller state, pause/recovery, stale-review invalidation, recurring updates, and evaluated Evo changes.
- Final-product integration with remote `main`. The separate histories have since been inspected and fetched; publication uses the dedicated branch described in the [Git workflow](git-workflow.md), without claiming a merge of those histories.
- Final identity details, submission archive, archive extraction, and a full offline final-project review.

These are outstanding work, not passing checks. The proposed agent/controller design requires owner review before the long-running implementation begins.
