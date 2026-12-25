# Tiltwise build contract

Updated 2026-12-24. The owner selected Tiltwise and authorized the company build. This contract defines the implemented research prototype, acceptance evidence and remaining limits. The mandate excludes trading.

## Customer outcome

Produce a recurring portfolio-review brief that explains style performance, six-sleeve portfolio exposure, benchmark differences and declared scenarios with traceable evidence. The analyst should understand what changed, how the supplied allocation differs from its benchmark, what assumptions constrain the conclusion and what deserves further investigation.

The product includes deterministic evidence, an interpretable report, two independent critic roles in two clean rounds, an exact-artifact release record and a portable delivery manifest. Financial results may be inconclusive. There is no performance target, trading authority or claim that a synthetic example is real market evidence.

## Build milestones and exit evidence

| Milestone | Deliverable | Exit evidence | Current status |
| --- | --- | --- | --- |
| Foundation | Existing six-series monthly calculator, synthetic fixture and packet | Historical 14-test record and independent source-row calculations | Preserved; see [legacy record](../legacy-foundation-2026-12-21.md) |
| Company and service contract | Customer, scope, annotated architecture, role and permission contracts | [Company](../company.md), [workflow](../workflow.md) and root README | Implemented; distinguish current six-sleeve scope from wider holdings-mapping proposals |
| Portfolio analytics | Source identities, horizons, exposure, benchmark, historical risk and scenarios | Independent arithmetic and failure cases; unit and missingness gates | Historical independent real-source checks; fresh analytics regressions and complete export reproduction passed |
| Durable controller | Intake, dispatch, acceptance, review, recovery, release and packaging | Exact receipt repeats, conflicting/stale rejection, finite revisions and durable state | Regressions cover rejected handoffs, interrupted replacement, candidate-review invalidation and cap blocking |
| Host integration | Native adapter, five skills and six role definitions | Actual separate model-context returns through a recorded route | Twelve corrected-role peers reconciled; native registration/status and one accepted analyst return verified; native delivery timed out at the writer; peer tools instruction-limited |
| Reviewed delivery | Useful report bound to immutable evidence | Four clean reviews and substantive owner release | Two corrected cases released; original defective drafts and missed reviews preserved |
| Recurring operations | New observation, operating correction, interrupted run and recovery | Prior case preserved, fresh review and no duplicate acceptance | Separate September/October releases; actual pause/resume and repaired interrupted output; no real provider-revision event or scheduler shown |
| Evaluated improvement | Scoped change based on an observed weakness | Fixed comparison criteria, baseline/candidate cases, independent decision and rollback | `focus-range-v1` completed and exact analyst-only schema alignment adopted; all four held-out outputs passed, no reliability/performance gain shown |
| Portable handover | Implementation, selected research evidence and complete development history | Actual extraction, byte/history checks and offline tests | Verified full-history extraction passed 38 tests and repository checks; full private source/exports excluded; bounded object screen is not an arbitrary-secret guarantee |

The [verification register](../verification.md) is the authority for executed checks. Review milestones independently: calculator correctness, host execution, research usefulness, release, and packaging establish different facts.

The [verification register](../verification.md) distinguishes the earlier 38-test extracted execution from later local regressions, historical numerical acceptance, actual host provenance, research release, browser measurements and bounded privacy screening. Exact source/candidate identities and publication exclusions accompany each evidence record.

## Data and analytical contracts

The existing monthly input is UTF-8 CSV, optionally with a byte-order mark. Its unique required columns are `Date`, `SMALL LoBM`, `ME1 BM2`, `SMALL HiBM`, `BIG LoBM`, `ME2 BM2`, and `BIG HiBM`. Dates use `YYYY-MM`. The requested month and immediately preceding calendar month must exist. Duplicate dates, ambiguous headers, malformed rows, invalid selected numbers, and non-finite values are rejected. Raw source bytes remain unchanged.

The original calculator packet contains `schema_version`, `source`, `requested_month`, `previous_month`, `observations`, `spread_changes` and `limitations`. The newer analytics emits `month`, `units`, `source`, `metrics`, `observations`, `unavailable` and `limitations`. Both identify source bytes; observations retain CSV line provenance. Whole-file digests can change when unused future rows change without changing selected metrics.

The operating source is the official Kenneth R. French value-weighted monthly six-portfolio table. Acquisition and normalization preserve a raw archive, normalized CSV and source manifest privately. The 2026-12-21 snapshot covers 1926-07 through 2026-10 with percent units; the [verification register](../verification.md) retains the reported digests. `examples/mandate.json` supplies approved house weights and scenario assumptions, not real client holdings. Reject provider missing tokens `-99.99` and `-999` before financial calculations.

For the Tiltwise service, an approved request must specify the research period, source identity and permission, units and return conventions, required horizons, supplied weights and mapping where applicable, benchmark definition, and explicit scenario assumptions. The delivered request schema must make required fields and supported values inspectable. Do not silently fill absent holdings, mappings, publication dates, or financial conventions.

- Six-style comparisons use the documented size/book-to-market groups; no published factor replication is implied.
- Declared `percent` or `decimal` units, adequate contiguous history and a stated horizon permit compounding, wealth risk and scenarios under that assumption. Normalized bytes do not independently verify units. Distinct `source` mode preserves unknown units and blocks those calculations.
- Exposure uses exactly six supplied nonnegative sleeve weights summing to one. Missing sleeves, unknown sleeves and invalid sums are rejected; arbitrary holdings classification is outside this version.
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

The original cases reached ready but falsely blocked available metrics despite `units=percent` and `unavailable=[]`; four reviews each missed the defect. Owner inspection withheld release. The [corrected execution record](../evidence/corrected-research.md) identifies both preserved originals, fresh replacements, twelve distinct role contexts, raw-response identities, original-peer repairs and exact released candidates. All nineteen requested available horizon/risk/scenario claims are present in each accepted brief.

For a complete released export, run `python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD` from the repository root with its directory substituted. The standalone verifier now enters `operating_version` for new runs; historical released exports retain their original identity. It reproduces the financial evidence and reconciles required files and release/candidate/reproduction/review/receipt/job identities. Both actual private exports passed, including from extracted code; those private inputs are excluded from the public archive. The [selected reports](../evidence/released/README.md) and evaluated experiment remain inspectable offline within their documented limits.

The separate preregistered `focus-range-v1` experiment used four genuine fresh peer outputs on held-out February 2024 declared-percent and November 2022 source-unit cases. Baseline/proposed focus counts were 25/29 and 9/15; all passed. An independent evaluator recommended exact analyst-only schema alignment with no criterion regression. The owner adopted the one-line `minItems=1`/`maxItems=30` change; isolated byte-exact rollback passed, eight live inputs were unchanged, and all 55 artifact hashes were independently recomputed by the coordinator. Neither baseline failed, so no reliability or performance gain is shown. This schema change does not fix the semantic writer failure; unit-limitation and writer/critic corrections require separate fresh validation.

## Acceptance demonstrations

1. Reproduce the legacy monthly calculation, including a negative but improving spread, year rollover, immediate-prior-month requirement, malformed input rejection, and observation cutoff.
2. Independently verify wider metrics on hand-checkable synthetic values; reject unknown-unit compounding, inadequate history, invalid weights and incompatible comparisons.
3. Complete a genuine host-backed analyst/writer/two-critic case, retaining request and return identities. Label any prepared replay separately.
4. Reject unsupported material claims; validate review invalidation and finite-cap blocking with focused regressions. Actual semantic correction must use fresh roles/reviews and substantive owner inspection; do not claim the original critics caught it.
5. Accept exact receipt repeats idempotently; reject conflicting, stale, wrong-role and evidence-mismatched returns. Changed evidence must not inherit earlier acceptance.
6. Interrupt after dispatch and after a return is saved; recover from persisted state without repeating accepted work or releasing twice.
7. Preserve separate identities for new periods and operating corrections. A real revised-provider-source event remains unobserved; do not relabel operating supersession as provider revision.
8. Release only the exact reviewed candidate under owner authority. Inspect the output manifest and extracted package; run the standalone verifier against the released export and extracted copy, compare host identifiers with the actual transcript, and verify privacy separately.
9. Preserve the completed schema-alignment experiment, independent recommendation, narrow adoption and rollback evidence. Do not inflate all-pass results into reliability/performance gains or a semantic writer fix; apply the same evaluation standard to later changes.

## Completion record

Document environment, implementation/input identities, actual commands or host invocations, failures and limitations. Every review round is committed, pushed normally to `main` and checked against the live remote before the next. Earlier review rounds were published on `final-project`; their complete history is preserved in `main`. Packaging excludes host checkpoints, local configuration, private source and notes. The public README remains a company document; any required personal identification belongs only in the confirmed private handover copy.

## QT implementation increment

The owner authorized implementing the QT workflow plugin. This is a Copilot SDK port for the existing Tiltwise portfolio service and current GPT host, preserving the selected financial product. The Kimi-specific installation format and the QT momentum example are not presented as this product's implementation.

1. Extend the existing controller authority with an opt-in QT intake, frozen timing/attempt policy, revision-bound attempts, explicit terminal cancellation and linked updates. Use the existing state file, locks, input snapshots and review gates. Stale attempts are quarantined without consuming the current worker's allowance. Deadlines are checked at transitions; the native adapter also requests host-enforced timeouts. A pause counts toward the disclosed wall-clock budget.
2. Implement a separate evidence-bound improvement flow: identify the observed weakness and exact baseline/proposal files; reserve matched evaluation cases before recording outcomes; retain actual executions, independent review, adoption or retention, and verified rollback. Never treat constructed fixtures as real model results or let a reviewer adopt its own proposal. New research resolves the adopted files once at intake; existing cases keep their original identity.
3. Add `/qt:start`, `/qt:evo` and schema-bound tools to the existing SDK extension, preserving the existing delivery interfaces. Start creates or deduplicates intake; recovery uses saved work; updates identify a released parent. No plugin command grants research release or trading authority. Add focused Python regressions and Node tests using an explicitly labelled fake host for adapter contracts. Attempt real registration separately and record the actual result.
4. Validate each increment, commit and push to `main`, and read the live remote SHA before continuing. Preserve historical releases, raw source and private traces. Final verification includes actual controller runs and native registration where available; blocked native execution is not replaced with fabricated delegation.
