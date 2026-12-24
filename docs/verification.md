# Verification register

Updated 2026-12-24. A result applies only to the files, inputs, versions, and environment that were checked. A specification, source file, mock return, or historical report is not a fresh model-backed execution.

Current acceptance: both corrected September/October candidates were substantively inspected and released by the delegated manager on 24 December. Each complete private export reproduced 144 metrics, six accepted returns and four clean reviews. [Selected accepted reports](evidence/released/README.md) and [actual execution provenance](evidence/corrected-research.md) describe their scope and exclusions. Both defective original drafts remain held. Earlier dated preparation statements below describe historical checkpoints; browser and final portable-archive verification remain pending.

The predecessor calculator's actual recorded checks are preserved in the [dated legacy record](legacy-foundation-2026-12-21.md). They are historical evidence and do not certify the new Tiltwise service. This documentation revision does not rerun them.

## Current build

| Check | Status | Evidence required before completion |
| --- | --- | --- |
| Documentation consistency, relative links, and whitespace | Checked 2026-12-21 | Eight Markdown files, 50 relative links and 19 PowerShell samples checked; no whitespace, fence, stale-status or editor findings; scoped `git diff --check` clean |
| Integrated regression suite | 30 tests passed in 8.667 seconds, reported 2026-12-21 | Supersedes the earlier 29-test result; three focused tests reproduced four failures before the fix; documentation task did not rerun the suite |
| Legacy calculator regression | Included in reported integrated run | Preserve the existing legacy cases; the 30-test result is separate from the historical 14-test record |
| Tiltwise CLI and request schema | Four real invalid-input rejections, original workflows through ready, and analyst dispatch/acceptance boundaries reported | Exact analyst-only `minItems=1`/`maxItems=30` adopted; fresh correction, release/export and broader boundary coverage remain distinct |
| Multi-horizon, portfolio and benchmark analytics | Independent real-source numeric checks and frozen-run reproduction reported for both original months | 32 exact rational metrics per month plus independently computed drawdown/sample-standard-deviation risk matching within `1e-13`; does not establish arbitrary-source correctness |
| Declared units and scenarios | Percent/decimal/source regression included; mode-specific limitations corrected | Declared percent/decimal permits supplied calculations under that assumption and adequate history; source mode blocks unit-dependent metrics; preserve coverage/scenario caveats |
| Controller gates | Historical September rejection, October acceptance/idempotency and both originals reaching ready reported | Exact pending job preservation retained; clean returns do not establish semantic correctness; remaining operating rejection/budget paths not all demonstrated |
| Independent reviews and bounded repair | Genuine writers and four clean reviews each on the original candidates; owner rejected their substantive usefulness | Preserve passes and failure: both briefs falsely blocked available metrics; fresh correction and four fresh reviews pending; exhausted-budget outcome remains separate |
| Native host adapter | Launch blocked; model execution unverified | Syntax and bounded bootstrap/import checks reported successful; current host launch provider rejects the extension before Node starts |
| Manual host execution and reusable skills | Genuine original analyst/writer/critic flows completed through ready | Saved-job reads observed; peer tools available and limits instructional, not a sandbox; fresh corrected completion pending |
| Recovery | October controller resumed: revision 3 paused to revision 4 working | Original pending analyst job and evidence digest verified unchanged; full workflow recovery remains pending; no native pause claimed |
| Recurring update | Pending | New period or changed source creates a separately reviewed case; prior delivery remains identifiable |
| Owner-authorized research release | Withheld on both originals | Ready revisions 13/15 and four passes each did not justify release; no release/export or final rendered delivery claimed |
| Standalone export verifier | Focused regression and seven workflow tests passed, reported 2026-12-21 | Checks source/request/evidence reproduction and release/manifest/candidate/four-review/receipt/job bindings; actual service delivery verification remains pending |
| Package portability and privacy | Preliminary company archive and filename-only privacy checks passed; final acceptance pending | Scoped extraction/history/offline/path checks below do not verify final delivery or attest arbitrary secret absence |
| Reusable improvement | `focus-range-v1` completed, independently evaluated and exact analyst-only schema alignment adopted | Four held-out outputs all passed; rollback and 55 hashes checked; no demonstrated reliability/performance gain or semantic writer fix |
| Other Python versions and operating systems | Unverified | Named environments and actual results |

Pending means no passing result is asserted here. Replace a row only after execution, with date, command, environment, artifact identity, result, and remaining limits. Record failures as well as successes. Distinguish deterministic checks, a replay with prepared returns, and a fresh host-backed workflow.

## Host route status

The native adapter and five reusable skills are included. The integration specialist reported that the current host rejects extension launch before Node starts; no native workflow or model execution is established. Successful syntax and import/bootstrap checks cover a different boundary and do not resolve that limitation.

Both earlier lightweight `explore` research attempts ended before any model turn with `total_turns: 0` and HTTP 400, `The requested model is not supported.` No analyst output exists from them; they are failed launch attempts, not executed research or running work. Native launch and lightweight explore launch are unavailable in this environment.

The coordinator reports genuine analyst, writer and critic execution through host `create_session` peers using the current supported provider without a model override, completing both original cases through ready. Actual traces show saved full-job reads. Tools are available; limits are instructions, not a sandbox, enforced read-only access, `tools: []`, native journaling or native memoization. Only the native adapter declares `tools: []`. The [manual recipe](workflow.md#manual-host-io-recipe) records this route separately from failed native/lightweight launches.

| Review month | Original run ID | Ready revision | Frozen candidate SHA-256 |
| --- | --- | --- | --- |
| 2026-09 | `8369e8b330f27f2c16f61e60` | 13 | `1414fb4621be24512999345e376b421bce111929e7ee3478505c4b49e4ce45f4` |
| 2026-10 | `fc95099f00b96b1dab79aeff` | 15 | `f6b9f76bcb544cbf3bf716b6abc7a9ec40f3d8b11735cdeffa5c55101ff256e4` |

Each original completed a genuine writer and four clean reviews. The owner then withheld release: both writers falsely described computed horizons, wealth risk and scenarios as blocked pending source-unit confirmation despite `evidence.units=percent` and `unavailable=[]`. The reviews passed this semantic error. All original runs, outputs and passes remain preserved; they are not released deliverables, and the private hold record is not published.

Historical handoffs remain valid observations: September's initial 31-ID response failed `focus_metrics must be a list with 1 to 30 entries`, preserving analyst job `22d3e36eade3fbe6619d9445` without editing the return or relaxing the gate. October's 27-ID return for analyst job `9ce8633050c58b49f4828148` was accepted, identical reacceptance was idempotent, and writer job `76ce259fb9bd0f5fc67456c3` was persisted. Before acceptance, October resumed from paused revision 3 to working revision 4 with its pending job and evidence digest unchanged; this verifies controller recovery separately from native checkpointing.

The owner selected a new operating version and fresh intakes from the same original requests/source. No state rewind, migration, reused passes or new owner-revision command is authorized. This deliberate supersession replaces the earlier instruction to freeze operating files until release: unsafe originals remain unreleased. The corrected version emits mode-specific unit limitations and instructs writers and critics to reconcile `units`, `metrics`, `unavailable` and requested coverage. The separately evaluated analyst schema alignment is also adopted. A single worker is executing fresh analysts/writers/critics and will stop before release. Replacement IDs and completion are not asserted without worker/coordinator verification. Corrected execution, owner release/export, browser inspection and final archive acceptance remain pending.

## Reported integration checks

The coordinator reports the latest complete integrated standard-library suite passed **all 30 tests in 8.667 seconds**, superseding the earlier 29-test result. Before the correction, three focused tests reproduced four failures. Percent/decimal/source regressions now cover mode-specific limitations, and dispatched analyst-schema boundaries match acceptance at 1–30 entries. The editor Problems check found no errors in the four changed Python files. This is attributed execution evidence, not a suite rerun by this documentation task or proof of corrected delivery quality. Earlier Node syntax, Git whitespace and repository integrity checks cover different boundaries from native launch or specialist output quality.

Independent acceptance records report four real invalid-input rejections and real-source arithmetic for both original months: 32 exact rational metrics each, plus independently computed drawdown and sample-standard-deviation risk matching within `1e-13`, with frozen-run reproduction. Raw records remain private. These bounded numerical/input checks do not establish correctness for every input or that the writers interpreted available metrics correctly.

The standalone `src/verify_delivery.py` was reported committed and pushed in `65dccf66a28cda31c4cfbf1f75177beb857989cf`. Its focused export-integrity regression and all seven workflow tests passed, and October's full deterministic evidence recomputes exactly. These checks do not establish a released operating case; genuine peer analyst outcomes are recorded separately above.

The verifier reproduces the source/request/evidence result, checks the release manifest and candidate, and reconciles four clean reviews with accepted receipts and saved jobs. It explicitly cannot attest host execution independently: recorded host identifiers must be compared with the actual host transcript. Its regression result is separate from verification of an actual service export, which remains pending alongside final archive verification.

The native adapter/skills milestone `4cedd76` was reported pushed with local and remote revisions matching. Original operating identities remain historical; fresh intakes bind the corrected version. The controller resume above is verified as reported; full workflow recovery remains pending. A pushed milestone alone does not certify later active runs.

The current documentation check used local PowerShell path resolution, the PowerShell syntax parser, file inspection, a scoped Git whitespace check, and the editor Problems tool. It covered eight Markdown files: the README, company, workflow, build contract, verification register, engineering applicability, Git conventions, and dated legacy record. All 50 checked relative links resolved and all 19 PowerShell samples parsed, with no whitespace, fence or stale-status findings. The retained audit link path preserves compatibility with earlier references. Parsing a command is not executing it. Mermaid rendering, the delivered CLI, and financial/model behavior were not exercised by these documentation checks.

## Correctness review iterations

Each iteration is verified and published before the next begins. These checks apply the source-contract, deterministic-calculation, explicit-handoff and durable-evidence methods described in the engineering audit.

| Round | Finding and change | Verification |
| --- | --- | --- |
| 1 | Acquisition previously truncated a malformed monthly row and accepted invalid, duplicate or reversed months. Parsing now rejects these explicitly and handles an empty monthly section. | Focused acquisition regressions; original source bytes are preserved. |
| 2 | Verified that a total loss leaves wealth at zero despite later positive returns; cumulative loss and drawdown remain complete losses. Percent/decimal scaling preserves compounded returns and historical risk. | Analytics regressions include a cross-unit tolerance of less than `1e-46`; no financial formula changed. |
| 3 | Checked rejected model handoffs for unknown metrics, a different job label, extra fields, duplicate claims, non-exact value strings and unchecked numeric prose. | Each rejection preserves the state bytes and creates no accepted return or candidate. Existing operating rules are unchanged. |
| 4 | Injected a filesystem failure during atomic state replacement, then resumed the saved dispatch. Paused returns remain rejected; repeated identical acceptance remains idempotent. | Original state bytes survive the interruption, the write lock is released, and the same job completes once after recovery. |
| 5 | Reconciled twelve actual corrected-role conversations and full long responses to saved jobs, raw bytes and accepted receipts; preserved both held originals and identical financial registries. | [Execution and recovery record](evidence/corrected-research.md): twelve distinct peers and full-job reads; four clean reviews per corrected case. Substantive release remains separate. |
| 6 | Inspected and released the two exact corrected candidates under delegated manager authority; selected original report bytes for publication. | Each private export reproduces 144 metrics, six accepted returns and four clean reviews; all nineteen requested available metric claims are covered. [Public selection limits](evidence/released/README.md) distinguish reports from complete exports. |
| 7 | Browser inspection found long exact decimals overflowing desktop and mobile reports. Added wrapping and a width-constrained grid; preserved original released bytes and generated separate reading renditions for the same candidates. | Browser checks cover desktop and mobile widths, exact card text, registry access and heading structure; escaping regression preserves untrusted text safely. |
| 8 | Four focused cases reproduced incomplete offline checks: omitted required files, conflicting state run identity, wrong reproduction source digest and wrong reproduction operating version. | The verifier now rejects each; complete actual September/October exports still reproduce all metrics and reviews. Integrity consistency is not host authentication. |
| 9 | Actual archive inspection found host checkpoint refs and a machine-path-bearing checkpoint blob in the copied local object store. Packaging now constructs only complete HEAD/branch/tag/remote-tracking history, preserving the original repository and excluding checkpoint-only objects, local logs and configuration. | A failing regression reproduced checkpoint inclusion. All thirteen workflow tests then passed, including byte preservation, non-shallow extraction, refs, `fsck`, private identity isolation and checkpoint-object absence. Actual extraction and full offline results are recorded below. |

## Evaluated analyst schema alignment

The preregistered `focus-range-v1` experiment compared baseline and proposed analyst schemas using four genuine fresh peer outputs on two held-out cases:

| Case | Units | Baseline focus count | Proposed focus count | Acceptance |
| --- | --- | --- | --- | --- |
| February 2024 | Declared percent | 25 | 29 | Both passed |
| November 2022 | Source | 9 | 15 | Both passed |

The independent evaluator recommended exact analyst-only schema alignment with the existing 1–30-entry gate and found no criterion regression. Neither baseline failed; no reliability or performance gain was shown. The owner adopted the exact one-line `minItems=1`/`maxItems=30` schema change during held-run supersession. Isolated byte-exact rollback passed, eight live inputs were unchanged, and the coordinator independently recomputed all 55 artifact hashes successfully. A selected [offline evidence bundle](evidence/focus-range-v1/README.md) contains the four byte-exact analyst responses, frozen schemas, documented projections and original/public hashes. Complete private records, provider source files and machine paths remain excluded. Path-scoped Git attributes preserve the bundle's recorded bytes across checkout. This is saved evidence from 21 December 2026, not a new experimental run. The schema change does not fix the semantic writer failure; the unit-limitation and writer/critic corrections require fresh delivery validation separately.

## Verified company archive, 24 December

The corrected archive at committed head `bca6e26065c4a5e4eca0265eec7d303ef14f5345` has SHA-256 `469279ea94c5da60d8bdfe1d0589579a6876c0b595db6e8e138eb1047884c5c3`. An actual new extraction preserved all 64 tracked files byte-for-byte, all development references and complete object ancestry, 24 HEAD commits and non-shallow history. Strict full `git fsck` passed. The only untracked file was the generated `PACKAGE.json`; no private runtime, environment, host checkpoints, hooks or logs were packaged.

From that extracted checkout, `python -m unittest discover -s tests -v` passed all 38 tests in 28.602 seconds. `python .\src\verify_repository.py` checked ten Python files and three repository/Node checks with no failures. Extracted verifier code also checked both complete private exports successfully: 144 metrics, six accepted returns and four clean reviews each. Those exports were external inputs to this check, not files in this archive. The selected public reports and experiment evidence are readable offline; the archive does not contain the full provider input or private role trace needed for full real-case recomputation.

All packaged objects, including any unreachable objects, were inspected by a bounded credential-signature and machine-path screen: 40 commits, 127 trees and 136 blobs, with no matches. The original machine-path-bearing checkpoint blob was absent, and the original repository retained it. This is evidence of the packaging boundary and specified patterns, not proof that arbitrary secrets or private prose are absent. This company archive predates final documentation acceptance and contains no confirmed personal identity.

## Historical preliminary company archive

The integration owner reports packaging from a clean, full-history local clone of `65dccf6`. Offline extraction retained hidden `.git`; `git rev-parse --is-shallow-repository` returned `false`, and HEAD retained 12 commits. Repository integrity checking exited successfully, with dangling-object notices. All 29 tests passed in 5.916 seconds; `verify_repository` reported 10 Python files, three checks and no failures. Generated `PACKAGE.json` was the only untracked file, as expected.

A filename-only privacy check examined 165 reachable-history object paths and 221 preliminary archive paths without finding excluded private filenames. Sanitized Git configuration had no remote URL. This is path/configuration evidence, not an attestation of arbitrary secret absence. The archive is preliminary company material; rendered delivery and final archive acceptance remain pending.

## Operating source acquisition

The integration owner reported successful acquisition on 2026-12-21 through `src/acquire.py` from the official Kenneth R. French archive, `6_Portfolios_2x3_CSV.zip`. The normalizer selects the value-weighted monthly table, changes `YYYYMM` dates to `YYYY-MM`, trims field whitespace, and emits LF CSV. It retains `provider.zip`, `returns.csv`, and `source.json` privately under `.tiltwise\sources\current\`.

| Snapshot property | Reported value |
| --- | --- |
| Observation coverage | 1926-07 through 2026-10 |
| Return units | Declared percent, value-weighted monthly portfolio returns; normalized bytes alone do not independently verify units |
| Raw archive SHA-256 | `9b2df595953a45509158ce7f3d5efbf0a652024f55bf0c3e7e0974e24cf1d088` |
| Normalized CSV SHA-256 | `b28024ee9fd2f815afd223986f0e1e5d0cce1fadb035305f7f9f17691923b686` |
| Allocation/benchmark/scenarios | Approved house assumptions in `examples/mandate.json`; not observed client holdings |

This acquisition report is attributed to the coordinator and was not independently rerun by the documentation task. Retrieval and normalization do not establish units independently, provider accuracy, historical publication timing or a redistribution licence. A later download may contain revised observations and a different digest; preserve snapshots and create a newly identified case. Deliberately selected factual numeric research extracts and derived briefs may be published with owner approval, provenance, visible declared assumptions and exact scope. Raw provider archives, unrelated private source and full private operating records remain excluded; no such records are published by this milestone.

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
- Declared percent/decimal units permit supplied horizons, wealth risk and scenarios under that assumption and adequate history. Normalized bytes do not independently verify units; source mode instead blocks those calculations. Preserve assumption/coverage caveats without falsely blocking computed metrics.
- Synthetic fixtures establish behavior on constructed inputs, not investment returns or customer adoption.
- Human names recorded at release establish the supplied approval record. Authentication and authority depend on the operating environment; a CLI field alone is not identity verification.
- A clean review is scoped to one candidate and its evidence. It does not confer trading authority, future-performance assurance, or approval of later system changes.
