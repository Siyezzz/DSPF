# Tiltwise build contract

Updated 2026-12-21. The owner selected Tiltwise and authorized the company build. This contract defines research delivery and verification; it does not expand the mandate into trading or turn pending checks into completed work.

## Customer outcome

Produce a recurring portfolio-review brief that explains style performance, portfolio exposure, benchmark differences, and declared scenarios with reproducible evidence. The analyst should be able to answer what changed, which supplied positions contribute to a tilt, what assumptions constrain the conclusion, and what questions deserve further investigation.

The product includes deterministic evidence, an interpretable report, two independent reviews, an exact-artifact release record, and a portable delivery manifest. Financial results may be inconclusive. There is no performance target, trading authority, or claim that a synthetic example is real market evidence.

## Build milestones and exit evidence

| Milestone | Deliverable | Exit evidence | Current status |
| --- | --- | --- | --- |
| Foundation | Existing six-series monthly calculator, synthetic fixture and packet | Historical 14-test record and independent source-row calculations | Preserved; see [legacy record](../legacy-foundation-2026-12-21.md) |
| Company and service contract | Customer, scope, annotated architecture, role and permission contracts | Consistent [company](../company.md), [workflow](../workflow.md), and README | Updated; documentation link, syntax and whitespace checks recorded |
| Portfolio analytics | Source manifest, multi-horizon style evidence, exposure, benchmark and scenarios | Independent arithmetic and failure cases; unknown-unit and missingness gates | Independent real-source checks for both original months and four real invalid-input rejections reported; corrected delivery pending |
| Durable controller | Intake, dispatch, acceptance, review, recovery, release and packaging commands | Valid lifecycle, idempotent receipt repeats, conflicting/stale rejection and bounded failure | Both original cases reached ready; owner withheld release; fresh correction, release/export and remaining failure paths pending |
| Host integration | Native adapter, five reusable skills and separate specialist contexts | Actual model-backed dispatch/return record through the selected route | Genuine original analyst/writer/critic flows completed through ready; peer tools remain available; native/lightweight launches unavailable |
| Reviewed delivery | Useful report linked to immutable evidence | Two independent critics in two clean rounds, owner-authorized release and manifest | Four clean reviews per original; owner withheld release over false metric-blocking claims; fresh correction execution pending |
| Recurring operations | New observation, revised input, interrupted run and recovery | Prior case preserved, fresh review, no duplicate delivery | October resumed at revision 4, original pending job/evidence unchanged; full workflow recovery pending |
| Evaluated improvement | Scoped change based on an observed weakness | Fixed comparison criteria, baseline/candidate cases, independent decision and rollback | `focus-range-v1` completed and exact analyst-only schema alignment adopted; all four held-out outputs passed, no reliability/performance gain shown |
| Portable handover | Public-safe source and research evidence archive | Inspected extraction and offline verifier run | Verifier regression and preliminary archive/offline/filename checks passed; arbitrary secret absence not attested; rendered delivery and final archive acceptance pending |

The [verification register](../verification.md) is the authority for executed checks. Review milestones independently: calculator correctness, host execution, research usefulness, release, and packaging establish different facts.

The coordinator reports all 30 integrated tests passing in 8.667 seconds; three focused tests reproduced four failures before the fix, and editor checks found no errors in the four changed Python files. Independent acceptance records cover four real invalid-input rejections, 32 exact rational metrics per original month and independently computed drawdown/sample-standard-deviation risk matching within `1e-13`, with frozen-run reproduction. Raw acceptance records remain private. Earlier verifier regression and preliminary archive checks remain scoped to their earlier versions: the clean full-history archive passed 29 tests offline in 5.916 seconds. These do not verify the corrected delivery or final archive; see the [verification register](../verification.md).

## Data and analytical contracts

The existing monthly input is UTF-8 CSV, optionally with a byte-order mark. Its unique required columns are `Date`, `SMALL LoBM`, `ME1 BM2`, `SMALL HiBM`, `BIG LoBM`, `ME2 BM2`, and `BIG HiBM`. Dates use `YYYY-MM`. The requested month and immediately preceding calendar month must exist. Duplicate dates, ambiguous headers, malformed rows, invalid selected numbers, and non-finite values are rejected. Raw source bytes remain unchanged.

The original evidence packet contains `schema_version`, `source`, `requested_month`, `previous_month`, `observations`, `spread_changes`, and `limitations`. It identifies source bytes and physical source lines. Decimal strings preserve numerical representation. A whole-file digest can change when an unused future row changes; selected numerical results and source identity are different concepts.

The operating source is the official Kenneth R. French value-weighted monthly six-portfolio table. Acquisition and normalization preserve a raw archive, normalized CSV and source manifest privately. The 2026-12-21 snapshot covers 1926-07 through 2026-10 with percent units; the [verification register](../verification.md) retains the reported digests. `examples/mandate.json` supplies approved house weights and scenario assumptions, not real client holdings. Reject provider missing tokens `-99.99` and `-999` before financial calculations.

For the Tiltwise service, an approved request must specify the research period, source identity and permission, units and return conventions, required horizons, supplied weights and mapping where applicable, benchmark definition, and explicit scenario assumptions. The delivered request schema must make required fields and supported values inspectable. Do not silently fill absent holdings, mappings, publication dates, or financial conventions.

- Six-style comparisons use the documented size/book-to-market groups; no published factor replication is implied.
- Declared `percent` or `decimal` units, adequate contiguous history and a stated horizon permit compounding, wealth risk and scenarios under that assumption. Normalized bytes do not independently verify units. Distinct `source` mode preserves unknown units and blocks those calculations.
- Exposure is a transparent mapping of supplied weights; missing classifications remain visible. Any normalization must be declared, not implicit.
- A benchmark requires explicit weights or source, compatible periods/units, and the same mapping definitions for comparisons.
- Scenario outputs are conditional on supplied assumptions and separated from observed returns and forecasts.
- Observation cutoffs do not prove point-in-time availability. Publication and revision limitations must accompany the output.

## Workflow and release contract

The sequence is intake, analyst, writer, evidence critic and controls critic in two clean rounds, ready, then owner-authorized release. At most three candidate versions are allowed. Python computes metrics and enforces gates; the host coordinates separate contexts. Analysts and writers do not approve their own work. Critics review the same frozen report and evidence. The manual route uses `create_session` peers on the supported provider without a model override. Traces show saved full-job reads; tools remain available and limits are instructions. It provides no enforced read-only access, `tools: []`, native journaling or native memoization. Only the native adapter declares `tools: []`.

Every accepted return must bind to its run, task, role, evidence and candidate as applicable. Missing or unsupported claims, stale returns and failed checks block progression. Revisions have a persisted finite budget. A revision changes candidate identity and invalidates prior review; budget exhaustion is an explicit non-release outcome. No hidden retry loop or automatic clean review substitutes for independent judgment.

Writers and both critics must reconcile `units`, `metrics` and `unavailable`. A declaration caveat does not block supplied computed metrics. Cover requested horizon, risk and scenario findings when present, explain recorded missingness when absent, and retain declared-unit, coverage and conditional-scenario limitations. Ready and clean returns do not establish useful delivery or override an owner hold.

Intake also binds the analytics/controller, company policy, native adapter and all five skill versions. Active runs require a new intake when any operating version changes. The owner selected a corrected operating version and fresh intakes from the same original requests/source, superseding the earlier wait-until-release instruction because the unsafe originals remain unreleased. Preserve original state, outputs and passes: no rewind, migration, reused passes or new owner-revision command. Released runs retain their original evidence and remain inspectable after upgrades. The [manual host recipe](../workflow.md#manual-host-io-recipe) preserves the exact prompt/schema and records actual agent IDs and tool availability before controller acceptance.

Run state belongs under the private, untracked `.tiltwise\runs\` root. `export RUN DEST` creates delivery artifacts for inspection, not automatic publication. Deliberately selected factual numeric research extracts and derived briefs may be published with owner approval, provenance, visible declared assumptions and exact scope; this does not establish a provider redistribution licence. Raw provider archives, unrelated private source, customer inputs and full private state remain excluded. Label synthetic inputs, prepared replays and actual host executions accurately.

Release records the owner, the exact reviewed candidate, both critics' passes in both rounds, implementation/evidence identities, and deliverable manifest. The approval covers research delivery only. A name supplied to a command does not authenticate a person; access control belongs to the operating environment. Reusable changes require a separate evaluation and adoption decision.

October's earlier resume, accepted 27-ID analyst response and idempotent repeat, and September's initial 31-ID rejection with pending job preserved remain recorded historical handoffs. Both original cases subsequently completed genuine writers and four clean reviews: September `8369e8b330f27f2c16f61e60` reached ready revision 13 and October `fc95099f00b96b1dab79aeff` ready revision 15. Exact candidate digests are in the verification register. The owner withheld release because both writers falsely blocked computed horizons, risk and scenarios despite `units=percent` and `unavailable=[]`. A single worker is executing fresh analysts/writers/critics under the corrected operating version and will stop before release. Fresh completion is pending, and no replacement completion or reused passes are claimed.

For an existing released export, run `python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD` from the repository root with its directory substituted. The standalone verifier is outside `operating_version`. It reproduces the full source/request/evidence result and checks manifest, release, candidate, four clean reviews, receipt and job bindings; it cannot attest host execution independently of the actual transcript or establish report usefulness. The preliminary privacy scan found no excluded private filenames among 165 reachable-history paths and 221 archive paths; sanitized Git config had no remote URL. It does not attest arbitrary secret absence. Corrected delivery, release/export, browser inspection and final archive acceptance remain pending.

The separate preregistered `focus-range-v1` experiment used four genuine fresh peer outputs on held-out February 2024 declared-percent and November 2022 source-unit cases. Baseline/proposed focus counts were 25/29 and 9/15; all passed. An independent evaluator recommended exact analyst-only schema alignment with no criterion regression. The owner adopted the one-line `minItems=1`/`maxItems=30` change; isolated byte-exact rollback passed, eight live inputs were unchanged, and all 55 artifact hashes were independently recomputed by the coordinator. Neither baseline failed, so no reliability or performance gain is shown. This schema change does not fix the semantic writer failure; unit-limitation and writer/critic corrections require separate fresh validation.

## Acceptance demonstrations

1. Reproduce the legacy monthly calculation, including a negative but improving spread, year rollover, immediate-prior-month requirement, malformed input rejection, and observation cutoff.
2. Independently verify wider metrics on hand-checkable synthetic values; reject unknown-unit compounding, inadequate history, invalid weights and incompatible comparisons.
3. Complete a genuine host-backed analyst/writer/two-critic case, retaining request and return identities. Label any prepared replay separately.
4. Reject an unsupported material claim, obtain a revised candidate, and rerun both independent reviews. Exercise the finite revision cap and record a non-release outcome.
5. Accept exact receipt repeats idempotently; reject conflicting, stale, wrong-role and evidence-mismatched returns. Changed evidence must not inherit earlier acceptance.
6. Interrupt after dispatch and after a return is saved; recover from persisted state without repeating accepted work or releasing twice.
7. Run a new period and revised-source case, preserving the earlier delivery and showing which evidence and reviews changed.
8. Release only the exact reviewed candidate under owner authority. Inspect the output manifest and extracted package; run the standalone verifier against the released export and extracted copy, compare host identifiers with the actual transcript, and verify privacy separately.
9. Preserve the completed schema-alignment experiment, independent recommendation, narrow adoption and rollback evidence. Do not inflate all-pass results into reliability/performance gains or a semantic writer fix; apply the same evaluation standard to later changes.

## Completion record

Document the actual environment, implementation version, input identity, command or host invocation, outputs, negative cases, and limitations. Preserve meaningful existing history. Publication follows [Git conventions](../git-workflow.md) only when authorized; documentation work can be complete without a commit or push. Do not include private notes, customer data, raw third-party materials, or machine credentials in a public handover.
