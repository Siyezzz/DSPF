# Verification register

Updated 2026-12-21. A result applies only to the files, inputs, versions, and environment that were checked. A specification, source file, mock return, or historical report is not a fresh model-backed execution.

The predecessor calculator's actual recorded checks are preserved in the [dated legacy record](legacy-foundation-2026-12-21.md). They are historical evidence and do not certify the new Tiltwise service. This documentation revision does not rerun them.

## Current build

| Check | Status | Evidence required before completion |
| --- | --- | --- |
| Documentation consistency, relative links, and whitespace | Checked 2026-12-21 | Eight Markdown files checked; relative links resolve and PowerShell samples parse; no whitespace, fence or editor findings; scoped `git diff --check` clean |
| Integrated regression suite | 29 tests passed in 7.075 seconds, reported 2026-12-21 | Latest complete-suite result supersedes the earlier 28-test report; documentation task did not rerun it |
| Legacy calculator regression | Included in reported integrated run | Preserve the existing legacy cases; the 29-test result is separate from the earlier historical 14-test record |
| Tiltwise CLI and request schema | Intake/dispatch, actual analyst rejection/acceptance, manual recovery and preliminary packaging reported | Writer completion, reviews, release/export and remaining invalid-request checks still required |
| Multi-horizon style analytics | Exact October evidence reproduction reported; broader acceptance pending | Independent numeric checks, insufficient history, missing months, rejection of provider tokens `-99.99`/`-999`, verified unit conversion, and unknown-unit compounding rejection |
| Portfolio and benchmark diagnostics | Pending | Weight validation, visible unclassified weight, mapping and benchmark reconciliation, compatible periods/units |
| Declared scenarios | Pending | Hand-checkable conditional calculations with assumptions and hypothetical labels |
| Controller gates | Genuine September rejection and October acceptance/idempotent repeat reported; seven workflow tests passed | September pending job preserved; October writer job persisted; remaining operating rejection/review paths still required |
| Independent reviews and bounded repair | Pending | Both critics pass two rounds in distinct contexts on the same frozen candidate; rejection/repair and exhausted-budget outcomes |
| Native host adapter | Launch blocked; model execution unverified | Syntax and bounded bootstrap/import checks reported successful; current host launch provider rejects the extension before Node starts |
| Manual host execution and reusable skills | Two genuine peer analysts executed and responses fully retrieved | September 31-ID return rejected; October 27-ID return accepted; traces show saved-job reads; tools available, limits instructional |
| Recovery | October controller resumed: revision 3 paused to revision 4 working | Original pending analyst job and evidence digest verified unchanged; full workflow recovery remains pending; no native pause claimed |
| Recurring update | Pending | New period or changed source creates a separately reviewed case; prior delivery remains identifiable |
| Owner-authorized research release | Pending | Exact reviewed candidate, both critics' passes in both rounds, owner record, and complete delivery manifest |
| Standalone export verifier | Focused regression and seven workflow tests passed, reported 2026-12-21 | Checks source/request/evidence reproduction and release/manifest/candidate/four-review/receipt/job bindings; actual service delivery verification remains pending |
| Package portability and privacy | Preliminary company archive and filename-only privacy checks passed; final acceptance pending | Scoped extraction/history/offline/path checks below do not verify final delivery or attest arbitrary secret absence |
| Reusable improvement | Pending | Observed weakness, fixed criteria, baseline/candidate evidence on separate cases, independent evaluation, adoption or retention decision |
| Other Python versions and operating systems | Unverified | Named environments and actual results |

Pending means no passing result is asserted here. Replace a row only after execution, with date, command, environment, artifact identity, result, and remaining limits. Record failures as well as successes. Distinguish deterministic checks, a replay with prepared returns, and a fresh host-backed workflow.

## Host route status

The native adapter and five reusable skills are included. The integration specialist reported that the current host rejects extension launch before Node starts; no native workflow or model execution is established. Successful syntax and import/bootstrap checks cover a different boundary and do not resolve that limitation.

Both earlier lightweight `explore` research attempts ended before any model turn with `total_turns: 0` and HTTP 400, `The requested model is not supported.` No analyst output exists from them; they are failed launch attempts, not executed research or running work. Native launch and lightweight explore launch are unavailable in this environment.

The integration owner reports two genuine analyst executions through host `create_session` peers using the current supported provider without a model override. Both responses are fully retrieved, and actual traces show the peers reading the saved full jobs. Tools are available; limits are instructions, not enforced read-only access, `tools: []`, native journaling or native memoization. Only the native adapter declares `tools: []`. The [manual recipe](workflow.md#manual-host-io-recipe) records this route separately from failed native/lightweight launches.

| Review month | Run ID | Analyst job ID | Latest reported observation |
| --- | --- | --- | --- |
| 2026-09 | `8369e8b330f27f2c16f61e60` | `22d3e36eade3fbe6619d9445` | Genuine peer returned 31 focus IDs; unchanged controller rejected the return and verified exact pending job preserved |
| 2026-10 | `fc95099f00b96b1dab79aeff` | `9ce8633050c58b49f4828148` | Genuine peer returned 27 focus IDs; accepted, identical repeat idempotent; writer job `76ce259fb9bd0f5fc67456c3` persisted |

September's actual rejection was `focus_metrics must be a list with 1 to 30 entries`; the response was not edited or the gate relaxed to force acceptance. October's identical accepted receipt was submitted again without duplicate acceptance. These are two genuine analyst executions with different acceptance outcomes. One host integration worker is continuing both flows through `ready`; no completed writer, reviews or releases are established.

Both cases use the normalized source SHA-256 below. Earlier unreleased intakes superseded by operating-version changes remain historical attempts. Bound operating files are frozen through release; the standalone verifier is outside that identity. Before acceptance, October resumed from paused revision 3 to working revision 4 with its original pending job and evidence digest unchanged. This controller recovery is distinct from peer execution and native checkpointing. Rendered delivery, final archive acceptance, full workflow recovery and evaluated improvement remain pending.

## Reported integration checks

The integration owner reports the latest complete integrated standard-library suite passed **all 29 tests in 7.075 seconds**, superseding the earlier 28-test result. This is an attributed execution result, not a rerun by the documentation task or evidence that model-backed delivery succeeded. Earlier reported Node syntax, Git whitespace and repository integrity checks cover different boundaries from native launch or specialist output quality.

The standalone `src/verify_delivery.py` was reported committed and pushed in `65dccf66a28cda31c4cfbf1f75177beb857989cf`. Its focused export-integrity regression and all seven workflow tests passed, and October's full deterministic evidence recomputes exactly. These checks do not establish a released operating case; genuine peer analyst outcomes are recorded separately above.

The verifier reproduces the source/request/evidence result, checks the release manifest and candidate, and reconciles four clean reviews with accepted receipts and saved jobs. It explicitly cannot attest host execution independently: recorded host identifiers must be compared with the actual host transcript. Its regression result is separate from verification of an actual service export, which remains pending alongside final archive verification.

The native adapter/skills milestone `4cedd76` was reported pushed with local and remote revisions matching. The recovery-skill clarification is recorded in the cases' operating identities. The controller resume above is verified as reported; full workflow recovery remains pending. A pushed milestone alone does not certify the later working tree or active runs.

The documentation check used local PowerShell path resolution, the PowerShell syntax parser, file inspection, a scoped Git whitespace check, and the editor Problems tool. It covered the README, company, workflow, build contract, verification register, engineering applicability, Git conventions, and dated legacy record. All checked relative links resolved and PowerShell samples parsed. The retained audit link path preserves compatibility with earlier references. Parsing a command is not executing it. Mermaid rendering, the delivered CLI, and financial/model behavior were not exercised by these documentation checks.

## Preliminary company archive

The integration owner reports packaging from a clean, full-history local clone of `65dccf6`. Offline extraction retained hidden `.git`; `git rev-parse --is-shallow-repository` returned `false`, and HEAD retained 12 commits. Repository integrity checking exited successfully, with dangling-object notices. All 29 tests passed in 5.916 seconds; `verify_repository` reported 10 Python files, three checks and no failures. Generated `PACKAGE.json` was the only untracked file, as expected.

A filename-only privacy check examined 165 reachable-history object paths and 221 preliminary archive paths without finding excluded private filenames. Sanitized Git configuration had no remote URL. This is path/configuration evidence, not an attestation of arbitrary secret absence. The archive is preliminary company material; rendered delivery and final archive acceptance remain pending.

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

For an existing released export, or its extracted copy, run the offline standard-library verifier from the repository root:

```powershell
python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD
```

Replace `YYYY-MM-DD` with the export directory. This command requires the released manifest, request, source, evidence, reviews and complete agent trace; an unreleased live run is not a released export. A nonzero exit reports verification failure. A successful integrity result still requires comparison of receipt identifiers with the actual host transcript before asserting genuine host execution. Running it on the final extracted delivery remains required despite the preliminary company archive checks above.

## Financial limits that remain material

- The historical external input did not declare units, publication times, revision history, or redistribution permission. It is not bundled and is not a portable source for current claims.
- Source integrity identifies bytes; it does not establish the provider's accuracy, licence, or point-in-time availability.
- Synthetic fixtures establish behavior on constructed inputs, not investment returns or customer adoption.
- Human names recorded at release establish the supplied approval record. Authentication and authority depend on the operating environment; a CLI field alone is not identity verification.
- A clean review is scoped to one candidate and its evidence. It does not confer trading authority, future-performance assurance, or approval of later system changes.
