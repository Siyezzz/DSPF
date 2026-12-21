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
| Portfolio analytics | Source manifest, multi-horizon style evidence, exposure, benchmark and scenarios | Independent arithmetic and failure cases; unknown-unit and missingness gates | Implementation included; final acceptance evidence pending |
| Durable controller | Intake, dispatch, acceptance, review, recovery, release and packaging commands | Valid lifecycle, idempotent receipt repeats, conflicting/stale rejection and bounded failure | Implementation included; final operating evidence pending |
| Host integration | Native adapter, five reusable skills and isolated specialist contexts | Actual model-backed dispatch/return record through the selected route | Two genuine peer analysts executed; September rejected, October accepted; native/lightweight launches unavailable |
| Reviewed delivery | Useful report linked to immutable evidence | Two independent accepted critics, owner-authorized release and manifest | Pending |
| Recurring operations | New observation, revised input, interrupted run and recovery | Prior case preserved, fresh review, no duplicate delivery | October resumed at revision 4, original pending job/evidence unchanged; full workflow recovery pending |
| Evaluated improvement | Scoped change based on an observed weakness | Fixed comparison criteria, baseline/candidate cases, independent decision and rollback | Pending |
| Portable handover | Public-safe source and research evidence archive | Inspected extraction and offline verifier run | Verifier regression and preliminary archive/offline/filename checks passed; arbitrary secret absence not attested; rendered delivery and final archive acceptance pending |

The [verification register](../verification.md) is the authority for executed checks. Review milestones independently: calculator correctness, host execution, research usefulness, release, and packaging establish different facts.

The integration owner reports all 29 integrated tests passing in 7.075 seconds, a passing focused export-integrity regression, seven workflow tests passing and exact October evidence reproduction. The verifier was committed and pushed in `65dccf66a28cda31c4cfbf1f75177beb857989cf`. A preliminary company archive from a clean full-history clone passed all 29 tests offline in 5.916 seconds; final delivery/archive acceptance remains pending in the [verification register](../verification.md). The two cases retain their post-clarification operating identities; earlier unreleased intakes remain superseded. Preserve the bound operating files through release.

## Data and analytical contracts

The existing monthly input is UTF-8 CSV, optionally with a byte-order mark. Its unique required columns are `Date`, `SMALL LoBM`, `ME1 BM2`, `SMALL HiBM`, `BIG LoBM`, `ME2 BM2`, and `BIG HiBM`. Dates use `YYYY-MM`. The requested month and immediately preceding calendar month must exist. Duplicate dates, ambiguous headers, malformed rows, invalid selected numbers, and non-finite values are rejected. Raw source bytes remain unchanged.

The original evidence packet contains `schema_version`, `source`, `requested_month`, `previous_month`, `observations`, `spread_changes`, and `limitations`. It identifies source bytes and physical source lines. Decimal strings preserve numerical representation. A whole-file digest can change when an unused future row changes; selected numerical results and source identity are different concepts.

The operating source is the official Kenneth R. French value-weighted monthly six-portfolio table. Acquisition and normalization preserve a raw archive, normalized CSV and source manifest privately. The 2026-12-21 snapshot covers 1926-07 through 2026-10 with percent units; the [verification register](../verification.md) retains the reported digests. `examples/mandate.json` supplies approved house weights and scenario assumptions, not real client holdings. Reject provider missing tokens `-99.99` and `-999` before financial calculations.

For the Tiltwise service, an approved request must specify the research period, source identity and permission, units and return conventions, required horizons, supplied weights and mapping where applicable, benchmark definition, and explicit scenario assumptions. The delivered request schema must make required fields and supported values inspectable. Do not silently fill absent holdings, mappings, publication dates, or financial conventions.

- Six-style comparisons use the documented size/book-to-market groups; no published factor replication is implied.
- Compounding requires verified return units and conventions, adequate contiguous history, and a stated horizon. Unknown units remain source units and inhibit compounding.
- Exposure is a transparent mapping of supplied weights; missing classifications remain visible. Any normalization must be declared, not implicit.
- A benchmark requires explicit weights or source, compatible periods/units, and the same mapping definitions for comparisons.
- Scenario outputs are conditional on supplied assumptions and separated from observed returns and forecasts.
- Observation cutoffs do not prove point-in-time availability. Publication and revision limitations must accompany the output.

## Workflow and release contract

The sequence is intake, analyst, writer, evidence critic and controls critic in two clean rounds, ready, then owner-authorized release. At most three candidate versions are allowed. Python computes metrics and enforces gates; the host coordinates separate contexts. Analysts and writers do not approve their own work. Critics review the same frozen report and evidence. The manual route uses `create_session` peers on the supported provider without a model override. Traces show saved full-job reads; tools remain available and limits are instructions. It provides no enforced read-only access, `tools: []`, native journaling or native memoization. Only the native adapter declares `tools: []`.

Every accepted return must bind to its run, task, role, evidence and candidate as applicable. Missing or unsupported claims, stale returns and failed checks block progression. Revisions have a persisted finite budget. A revision changes candidate identity and invalidates prior review; budget exhaustion is an explicit non-release outcome. No hidden retry loop or automatic clean review substitutes for independent judgment.

Intake also binds the analytics/controller, company policy, native adapter and all five skill versions. Active runs require a new intake when any operating version changes. Released runs retain their original evidence and remain inspectable after upgrades. The [manual host recipe](../workflow.md#manual-host-io-recipe) preserves the exact prompt/schema and records actual agent IDs and tool availability before controller acceptance.

Run state belongs under the private, untracked `.tiltwise\runs\` root. `export RUN DEST` explicitly creates delivery artifacts for inspection. Customer inputs and live customer run artifacts remain outside publicly staged files. A public sample must identify whether it is synthetic, a prepared replay, or an actual host execution.

Release records the owner, the exact reviewed candidate, both critics' passes in both rounds, implementation/evidence identities, and deliverable manifest. The approval covers research delivery only. A name supplied to a command does not authenticate a person; access control belongs to the operating environment. Reusable changes require a separate evaluation and adoption decision.

October run `fc95099f00b96b1dab79aeff` resumed from paused revision 3 to working revision 4 with analyst job `9ce8633050c58b49f4828148` and evidence unchanged. Its genuine peer response contained 27 focus IDs, was accepted, and identical reacceptance was idempotent; writer job `76ce259fb9bd0f5fc67456c3` was persisted. September run `8369e8b330f27f2c16f61e60` returned 31 IDs and failed `focus_metrics must be a list with 1 to 30 entries`; pending job `22d3e36eade3fbe6619d9445` was preserved. Two analyst executions are established; no writer completion, reviews or releases are claimed. A single host integration worker continues both cases through `ready`.

For an existing released export, run `python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD` from the repository root with its directory substituted. The standalone verifier is outside `operating_version`. It reproduces the full source/request/evidence result and checks manifest, release, candidate, four clean reviews, receipt and job bindings; it cannot attest host execution independently of the actual transcript. The preliminary privacy scan found no excluded private filenames among 165 reachable-history paths and 221 archive paths; sanitized Git config had no remote URL. It does not attest arbitrary secret absence. Rendered delivery, final archive acceptance and evaluated improvement remain pending.

## Acceptance demonstrations

1. Reproduce the legacy monthly calculation, including a negative but improving spread, year rollover, immediate-prior-month requirement, malformed input rejection, and observation cutoff.
2. Independently verify wider metrics on hand-checkable synthetic values; reject unknown-unit compounding, inadequate history, invalid weights and incompatible comparisons.
3. Complete a genuine host-backed analyst/writer/two-critic case, retaining request and return identities. Label any prepared replay separately.
4. Reject an unsupported material claim, obtain a revised candidate, and rerun both independent reviews. Exercise the finite revision cap and record a non-release outcome.
5. Accept exact receipt repeats idempotently; reject conflicting, stale, wrong-role and evidence-mismatched returns. Changed evidence must not inherit earlier acceptance.
6. Interrupt after dispatch and after a return is saved; recover from persisted state without repeating accepted work or releasing twice.
7. Run a new period and revised-source case, preserving the earlier delivery and showing which evidence and reviews changed.
8. Release only the exact reviewed candidate under owner authority. Inspect the output manifest and extracted package; run the standalone verifier against the released export and extracted copy, compare host identifiers with the actual transcript, and verify privacy separately.
9. Evaluate one observed reusable weakness with fixed criteria and separate comparison cases. Retain the baseline if evidence does not justify adoption.

## Completion record

Document the actual environment, implementation version, input identity, command or host invocation, outputs, negative cases, and limitations. Preserve meaningful existing history. Publication follows [Git conventions](../git-workflow.md) only when authorized; documentation work can be complete without a commit or push. Do not include private notes, customer data, raw third-party materials, or machine credentials in a public handover.
