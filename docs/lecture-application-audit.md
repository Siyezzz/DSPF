# Engineering applicability and evidence

Updated 2026-12-24 for Tiltwise. This document retains its existing path so older links continue to resolve. It maps considered engineering practices to implemented artifacts and bounded evidence. Earlier planning remains in repository history.

Tiltwise's usefulness must come from reliable research delivery: traceable calculations, useful interpretation, independent challenge, safe recovery, and explicit release. Standard financial formulas and familiar workflow patterns are not claimed as inventions or evidence of market novelty.

## Applicability matrix

| Practice | Why it applies | Required evidence | Current evidence |
| --- | --- | --- | --- |
| Define the customer and recurring decision | Prevent analytical output without a clear use | [Company brief](company.md), representative request, useful memo | Two monthly briefs passed substantive owner inspection; no external customer adoption or comparative usefulness study |
| Deterministic numerical core | Models should explain supplied results, not invent arithmetic | Inspectable Python, independent calculations and regression cases | Legacy [historical evidence](legacy-foundation-2026-12-21.md) retained; 32 exact rational metrics per original month plus independent drawdown/stdev risk within `1e-13` and frozen-run reproduction reported |
| Source and unit contracts | Incorrect scales and false blocking claims invalidate interpretation | Declared units, availability registry, coverage, source manifest and input gates | Four real invalid-input rejections and percent/decimal/source regressions reported; mode-specific limitations corrected, normalized bytes do not verify units independently |
| Minimal specialist team | Each context should contribute a distinct work product | Analyst, writer and two critic roles with actual identities | Twelve corrected-role contexts reconciled against full responses and saved jobs; two releases under [role contracts](workflow.md) |
| Structured handoffs | A fluent response must not bypass machine checks | Task/run/evidence/candidate identity and role schema | Rejected outputs preserve pending state; exact analyst 1–30 bounds align; complete extracted suite has 38 passing tests |
| Independent critique | Builders cannot supply their own acceptance | Distinct critic contexts review the same candidate; actual tools recorded | Original four-pass reviews missed false blocking; fresh correction/reviews followed by owner inspection produced accepted replacements |
| Bounded revisions | Unbounded retries obscure failure and cost | Persisted cap and explicit non-release | Focused regressions verify review invalidation and blocking at the three-candidate cap; constructed returns are labelled tests |
| Durable state and recovery | An interruption must not corrupt or duplicate delivery | Saved dispatch, receipt reconciliation and explicit failure | Actual pause/resume and original-peer interrupted-output repair; atomic-replace fault/idempotence regressions; no general crash guarantee |
| Recurring updates | New inputs or versions should not silently alter accepted research | New identity, retained prior evidence and fresh review | Separate September/October releases and operating-version supersession without reused passes; provider revision and automatic scheduling unobserved |
| Host tools and reusable skills | Instructions alone do not execute delegation | Supported registration or an explicitly recorded manual route, tool/skill availability, real specialist returns | Peer traces show saved full-job reads with tools available; limits are instructions, not enforced read-only access, native journaling or memoization; only native adapter declares `tools: []` |
| Owner release and mandate | Research delivery requires accountable authorization | Exact candidate approval/manifest; research-only mandate | Originals held; both replacements substantively inspected and released on 24 December under delegated authority |
| Reproducible delivery | A reviewer needs evidence beyond a remote link | Offline artifacts, complete history, source/release checks and extracted rerun | Actual full-history extraction, byte/reference equality, 38 tests and bounded all-object screen; private full exports verified separately and intentionally excluded |
| Evaluated improvement | Change should address an observed weakness | Baseline/candidate comparison, independent review, adoption/retention and rollback | `focus-range-v1`: four genuine held-out outputs all passed, exact analyst-only schema alignment adopted with rollback verified; no reliability/performance gain or semantic writer fix shown |
| Honest version history | Reviewers must distinguish implementation and claims over time | Focused changes, real checks, normal branch publication | [Git conventions](git-workflow.md); publication requires separate verification |

## Decisions and boundaries

The deterministic controller owns eligibility, budgets, evidence identity, and acceptance. The host supplies actual model contexts. The analyst interprets calculated evidence; the writer composes the customer brief. Two critics have different responsibilities and receive the same frozen candidate. The owner controls release and any adoption of reusable changes.

One-, three- and twelve-month returns, explicit six-sleeve weights, benchmark comparisons, historical risk and scenarios are implemented. Arbitrary security mappings are outside this version. Declared `percent` or `decimal` units and adequate history permit unit-dependent calculations under that assumption; source bytes do not independently verify it. Distinct `source` mode blocks those calculations. Writers and critics reconcile `units`, `metrics`, `unavailable` and requested coverage. Conditional scenarios are not forecasts. Deterministic correctness, genuine execution, usefulness and owner release require separate evidence.

September reached ready revision 13 and October revision 15 with four passes each, but both briefs falsely blocked available declared-percent results. Owner inspection preserved and held the originals. Fresh intakes under corrected instructions retained the same requests/source, used fresh roles/reviews and transferred no approvals. [Actual provenance](evidence/corrected-research.md) and [released reports](evidence/released/README.md) record completion, repairs, acceptance and presentation checks.

The separate preregistered schema experiment used held-out February 2024 percent and November 2022 source cases; baseline/proposed focus counts were 25/29 and 9/15, all passing. The independent evaluator found no criterion regression and recommended exact analyst-only schema alignment. Isolated byte-exact rollback passed, eight live inputs remained unchanged, and the coordinator independently recomputed all 55 artifact hashes. The adopted one-line schema change is not the semantic writer correction and establishes no reliability or performance gain.

Public evidence may include deliberately selected factual numeric research extracts and derived briefs with owner approval, provenance, visible declared assumptions and exact scope. This does not establish a provider redistribution licence. Raw provider archives, unrelated private source and full private operating records remain private; the [Git conventions](git-workflow.md) require deliberate inspection before publication.

Live brokerage access, automatic portfolio changes, strategy optimization, account administration, and unsolicited external communications are outside the research mandate. A custom application shell or additional agents should be justified by a customer need, rather than by architectural appearance.

## Evidence review standard

Use the [verification register](verification.md) for executed results. To promote a pending capability, record its actual command or host invocation, input identity, implementation version, output, check result, and limitations. A saved JSON file does not prove a model ran; a successful host tool invocation does not by itself prove the numbers or report are correct.

For a complete released export, run `python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD` from the repository root, substituting its directory. Both actual private exports passed full evidence and release/trace consistency verification, including with extracted code. They are external private inputs, not contents of the public package. Offline reports, exact selected artifacts, the projected experiment and synthetic regression inputs are included. Hashes do not independently attest execution or usefulness. Native launch remains blocked; peers have instruction restrictions, not a tool sandbox.

The dated [legacy record](legacy-foundation-2026-12-21.md) preserves earlier calculator checks and selected historical calculations. It establishes a foundation, not the operating status of Tiltwise, a novelty claim, or fresh validation of changed software.
