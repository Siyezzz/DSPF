# Verification register

Updated 2026-12-21. A result applies only to the files, inputs, versions, and environment that were checked. A specification, source file, mock return, or historical report is not a fresh model-backed execution.

The predecessor calculator's actual recorded checks are preserved in the [dated legacy record](legacy-foundation-2026-12-21.md). They are historical evidence and do not certify the new Tiltwise service. This documentation revision does not rerun them.

## Current build

| Check | Status | Evidence required before completion |
| --- | --- | --- |
| Documentation consistency, relative links, and whitespace | Checked 2026-12-21 | Eight Markdown files inspected; relative links resolve; no trailing whitespace, unbalanced code fences, or editor diagnostics; scoped `git diff --check` clean |
| Legacy calculator regression | Pending for this revision | Execute the existing standard-library suite against the final working tree |
| Tiltwise CLI and request schema | Pending | Successful help/intake/status/next/accept/resume/release/export/package invocations and rejected invalid requests |
| Multi-horizon style analytics | Pending | Independent numeric checks, insufficient history, missing months, rejection of provider tokens `-99.99`/`-999`, verified unit conversion, and unknown-unit compounding rejection |
| Portfolio and benchmark diagnostics | Pending | Weight validation, visible unclassified weight, mapping and benchmark reconciliation, compatible periods/units |
| Declared scenarios | Pending | Hand-checkable conditional calculations with assumptions and hypothetical labels |
| Controller gates | Pending | Accepted valid returns; rejected stale, duplicate, misassigned, incomplete, and evidence-mismatched returns |
| Independent reviews and bounded repair | Pending | Two distinct critic dispatches reviewing the same frozen candidate; rejection/repair and exhausted-budget outcomes |
| Actual host integration and reusable skills | Pending | Extension loaded by the host, five registered skill resources, genuine specialist dispatch/return identities and useful outputs |
| Recovery | Pending | Interrupted run resumed from durable state without accepting stale work, losing completed work, or delivering twice |
| Recurring update | Pending | New period or changed source creates a separately reviewed case; prior delivery remains identifiable |
| Owner-authorized research release | Pending | Exact reviewed candidate, both accepted reviews, owner record, and complete delivery manifest |
| Package portability and privacy | Pending | Extracted archive inspected for source/evidence completeness, secret/customer-data exclusion, and successful offline checks |
| Reusable improvement | Pending | Observed weakness, fixed criteria, baseline/candidate evidence on separate cases, independent evaluation, adoption or retention decision |
| Other Python versions and operating systems | Unverified | Named environments and actual results |

Pending means no passing result is asserted here. Replace a row only after execution, with date, command, environment, artifact identity, result, and remaining limits. Record failures as well as successes. Distinguish deterministic checks, a replay with prepared returns, and a fresh host-backed workflow.

The documentation check used local PowerShell path resolution and file inspection, a scoped Git whitespace check, and the editor Problems tool. It covered the README, company, workflow, build contract, verification register, engineering applicability, Git conventions, and dated legacy record. The retained audit link path preserves compatibility with earlier references. Mermaid rendering, the delivered CLI, and financial/model behavior were not exercised by these documentation checks.

## Operating source acquisition

The integration owner reported successful acquisition on 2026-12-21 through `src/acquire.py` from the official Kenneth R. French archive, `6_Portfolios_2x3_CSV.zip`. The normalizer selects the value-weighted monthly table, changes `YYYYMM` dates to `YYYY-MM`, trims field whitespace, and emits LF CSV. It retains `provider.zip`, `returns.csv`, and `source.json` privately under `.tiltwise\sources\current\`.

| Snapshot property | Reported value |
| --- | --- |
| Observation coverage | 1926-07 through 2026-10 |
| Return units | Percent, value-weighted monthly portfolio returns |
| Raw archive SHA-256 | `9b2df595953a45509158ce7f3d5efbf0a652024f55bf0c3e7e0974e24cf1d088` |
| Normalized CSV SHA-256 | `b28024ee9fd2f815afd223986f0e1e5d0cce1fadb035305f7f9f17691923b686` |
| Allocation/benchmark/scenarios | Approved house assumptions in `examples/mandate.json`; not observed client holdings |

This acquisition report is attributed to the integration owner and was not independently rerun by the documentation task. Retrieval and normalization do not establish analytics correctness, historical publication timing, or review completion. A later download may contain revised observations and a different digest; preserve snapshots and create a newly identified case.

## Reproduction commands

Run the established regression suite from the repository root:

```powershell
python -m unittest discover -s tests -v
python .\src\style_snapshot.py .\tests\fixtures\portfolios.csv 2020-02
```

Once delivered, use the Tiltwise CLI's documented help and a public-safe synthetic request for integration checks. Do not record an illustrative command as executed. Model work requires the reviewer's configured host access; deterministic calculations and saved evidence should remain inspectable offline.

## Financial limits that remain material

- The historical external input did not declare units, publication times, revision history, or redistribution permission. It is not bundled and is not a portable source for current claims.
- Source integrity identifies bytes; it does not establish the provider's accuracy, licence, or point-in-time availability.
- Synthetic fixtures establish behavior on constructed inputs, not investment returns or customer adoption.
- Human names recorded at release establish the supplied approval record. Authentication and authority depend on the operating environment; a CLI field alone is not identity verification.
- A clean review is scoped to one candidate and its evidence. It does not confer trading authority, future-performance assurance, or approval of later system changes.
