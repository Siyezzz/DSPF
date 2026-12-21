# Engineering applicability and evidence

Updated 2026-12-21 for Tiltwise. This document retains its existing path so older links continue to resolve. It replaces the predecessor planning audit with a review of the engineering practices relevant to a portfolio research service. Earlier text remains in repository history; no historical source review is presented as current product validation.

Tiltwise's usefulness must come from reliable research delivery: traceable calculations, useful interpretation, independent challenge, safe recovery, and explicit release. Standard financial formulas and familiar workflow patterns are not claimed as inventions or evidence of market novelty.

## Applicability matrix

| Practice | Why it applies | Required evidence | Current evidence |
| --- | --- | --- | --- |
| Define the customer and recurring decision | Prevent analytical output without a clear use | [Company brief](company.md), representative portfolio-review request, useful delivered memo | Customer and contract documented; usefulness evaluation pending |
| Deterministic numerical core | Models should explain supplied results, not invent arithmetic | Inspectable Python, independent calculations and regression cases | Legacy [historical evidence](legacy-foundation-2026-12-21.md) retained; exact October evidence reproduction reported, broader acceptance pending |
| Source and unit contracts | Incorrect scales invalidate returns and risk interpretation | Source manifest, schema checks, missingness and unit gates | Legacy limits documented; broader contract pending execution |
| Minimal specialist team | Each context should contribute a distinct work product | Analyst, writer, evidence critic, controls critic with actual host identities | Two genuine peer analyst responses retrieved; September rejected, October accepted; writer/reviews/release pending under [role contracts](workflow.md) |
| Structured handoffs | A fluent response must not bypass machine checks | Task identity, run/candidate/evidence binding, role schema, rejection cases | September's 31 focus IDs rejected with pending job preserved; October's 27 accepted, repeat idempotent and writer job persisted; 29 integrated tests passed |
| Independent critique | Builders cannot supply their own acceptance | Separate critic contexts instructed to review the same frozen candidate without editing it; actual tools recorded | Required; actual dispatch and return evidence pending |
| Bounded revisions | Unbounded retries obscure failure and cost | Persisted repair budget and explicit non-release on exhaustion | Required; edge-case execution pending |
| Durable state and recovery | An interruption must not corrupt or duplicate delivery | Resume from checkpoint, reconcile pending work, handle exact receipt repeats idempotently and reject conflicts/stale returns | October controller resumed from paused revision 3 to working revision 4, original job/evidence unchanged; full workflow recovery pending |
| Recurring updates | New data should not silently alter accepted research | New case identity, retained prior evidence, invalidated old reviews | Required; changed-input and new-period cases pending |
| Host tools and reusable skills | Instructions alone do not execute delegation | Supported registration or an explicitly recorded manual route, tool/skill availability, real specialist returns | Peer traces show saved full-job reads with tools available; limits are instructions, not enforced read-only access, native journaling or memoization; only native adapter declares `tools: []` |
| Owner release and mandate | Research delivery requires accountable authorization | Exact candidate approval and delivery manifest; no execution permissions | Contract documented; release demonstration pending |
| Reproducible delivery | A reviewer needs evidence beyond a remote link | Documented setup, source/request/evidence reproduction, release and trace bindings, extracted-package rerun | Verifier regression and preliminary full-history archive/offline/path checks passed; rendered delivery and final archive acceptance pending; filename checks do not attest arbitrary secret absence |
| Evaluated improvement | Change should address an observed weakness | Baseline/candidate comparison, independent review, adoption/retention and rollback | Pending; no improvement result asserted |
| Honest version history | Reviewers must distinguish implementation and claims over time | Focused changes, real checks, normal branch publication | [Git conventions](git-workflow.md); publication requires separate verification |

## Decisions and boundaries

The deterministic controller owns eligibility, budgets, evidence identity, and acceptance. The host supplies actual model contexts. The analyst interprets calculated evidence; the writer composes the customer brief. Two critics have different responsibilities and receive the same frozen candidate. The owner controls release and any adoption of reusable changes.

Multi-horizon returns, portfolio mappings, benchmark comparisons, and scenarios are in scope when their data contracts are met. Unknown units inhibit compounding. Missing classifications remain visible. Conditional scenarios are not forecasts. A claim of operational completeness requires both deterministic validation and actual model-backed execution, with their evidence recorded separately.

Live brokerage access, automatic portfolio changes, strategy optimization, account administration, and unsolicited external communications are outside the research mandate. A custom application shell or additional agents should be justified by a customer need, rather than by architectural appearance.

## Evidence review standard

Use the [verification register](verification.md) for executed results. To promote a pending capability, record its actual command or host invocation, input identity, implementation version, output, check result, and limitations. A saved JSON file does not prove a model ran; a successful host tool invocation does not by itself prove the numbers or report are correct.

For an existing released export, run `python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD` from the repository root, substituting its directory. The standard-library verifier checks full source/request/evidence reproduction and manifest, release, candidate, four-clean-review, receipt and job bindings. Its successful integrity checks cannot independently attest host execution; compare receipt identifiers with the actual host transcript. The reported tests, two peer analyst executions and preliminary archive checks do not complete rendered delivery, final archive acceptance or evaluated improvement. Native/lightweight launch failures remain separate from the successful peer route.

The dated [legacy record](legacy-foundation-2026-12-21.md) preserves earlier calculator checks and selected historical calculations. It establishes a foundation, not the operating status of Tiltwise, a novelty claim, or fresh validation of changed software.
