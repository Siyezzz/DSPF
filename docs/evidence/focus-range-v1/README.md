# Analyst focus-range schema experiment

This preregistered comparison aligns the analyst schema with the controller's existing 1–30 focus-metric limit. A development response selected 31 metrics and was rejected. The exact candidate adds only `minItems: 1` and `maxItems: 30` to analyst `focus_metrics`; acceptance limits and financial formulas are unchanged.

## Observed results

| Historical case | Baseline focus count | Proposed focus count | Existing validator / declared schema |
| --- | ---: | ---: | --- |
| March 2023–February 2024; declared percent | 25 | 29 | Both pass |
| December 2021–November 2022; undeclared source units | 9 | 15 | Both pass |

Four distinct analyst contexts completed one attempt each without repairs or substantive retries. A separate evaluator recommended the exact change, finding no criterion-level interpretation regression. **Both baselines passed: no reliability, efficiency, causal or financial-performance improvement was demonstrated.**

The plan was frozen at 07:14:09 UTC on 21 December 2026, before held-out analytics/responses. Selector recovery at 07:15:39 UTC preceded model outputs, consumed zero model attempts, and changed no proposal, cases or criteria. Original plan/runner/recovery hashes are retained. September/October outputs were development evidence only; complete development-to-held-out deduplication was not independently established.

## Read offline

- [bundle.json](bundle.json): controlled plan, requests, complete derived registries/observations, units/missingness, exact prompt prefixes, projected contexts, deterministic records, evaluator projection and subsequent disposition.
- [manifest.json](manifest.json): original/public hashes, byte counts, projection map, peer provenance and exclusions.
- [candidate.diff](candidate.diff), [baseline schema](schema-baseline.json), [proposed schema](schema-proposed.json): byte-exact frozen files.
- Actual unmodified responses: [percent baseline](ordinary-percent-2024-02-baseline.raw.txt), [percent proposed](ordinary-percent-2024-02-proposed.raw.txt), [source baseline](boundary-source-2022-11-baseline.raw.txt), [source proposed](boundary-source-2022-11-proposed.raw.txt).

Evaluator raw is **omitted** because it contains three machine-path links; its original hash/length and a non-verbatim parsed projection are retained. Only those three fields are replaced. All original private artifacts remain unchanged; broad transcripts are excluded.

Full jobs embed provider observations and are not published verbatim. Context projections omit only sleeve-return rows and CSV positions; complete derived metrics and original request values remain. Original full-job/prompt/evidence hashes identify private originals, not projections. `source.csv` and rollback-copy names are provenance aliases.

## Financial interpretation and publication limits

Selected historical derived research uses supplied attribution to the [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), six size/book-to-market portfolios, value weighted. Attribution/scaling are not independently authenticated. Provider archive/full normalized source are excluded; **no redistribution licence is granted or implied**. Retrieval metadata establishes no point-in-time availability.

House allocations are hypothetical. Each allocation rebalances to its **own** fixed weights; fees/costs/taxes/implementation constraints are excluded. Percent returns/risk, percentage-point differences and fractional weights remain distinct. Risk is historical; scenarios are conditional, without forecasts/probabilities/trade advice. Both scenarios imply absolute losses, including when relative impact is positive.

Frozen generic source-unit wording does **not** block available declared-percent metrics: its unavailable list is empty. Boundary mode has ten unavailable horizon/risk entries and no requested scenarios, not zero impact. Original current-return advisory flags were false negatives: selected monthly-return aliases match horizon-one values **and units** exactly. Original wording/records remain intact with these clarifications.

## Adoption is separate from release

The owner subsequently adopted the exact bounds but withheld both original READY drafts for a separate writer unit/availability error missed by reviewers. A new operating version and fresh intakes preserve originals and migrate no approvals. This supersedes historical pending-adoption language without releasing held drafts. This experiment did **not** test the writer correction; fresh correction evidence was pending in that decision.

Tools were host-available and instruction-limited, not sandbox-enforced. Model/provider versions, decoding, tokens, cost and attempt runtime are unknown. The 297.598816-second capture interval includes coordination/retrieval, not comparative latency. Two cases, no triggering-failure replay and no downstream integration test establish no general reliability conclusion.

## Integrity checks

Verify file hashes/lengths against `manifest.json` (self-excluded). Packaging checked 55 unchanged private hashes, exact copies, paired prompt/identity equality, schema scope, counts/known IDs and distinct provenance. Controller passes and byte-restoring isolated rollback are historical records. No new model attempt, live source edit, release, commit or push occurred. Hashes establish identity, not authenticity. Offline interpretation/schema review is supported; full source-data/model-generation reproduction is not.
