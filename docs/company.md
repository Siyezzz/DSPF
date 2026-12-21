# Tiltwise

**Understand the tilt. Show the evidence.**

Tiltwise is a specialised portfolio research company being built for independent investment teams and advisers that need clear, repeatable reviews of equity-style exposure and performance. It combines deterministic financial calculations with model-assisted interpretation and independent challenge. Its promise is inspectable research, not prediction or investment returns.

## Customer and usefulness

The primary customer is a portfolio analyst preparing a recurring investment review for a small asset manager, advisory research team, or investment committee. Inputs often arrive as separate return files, portfolio weights, benchmark definitions, and scenario assumptions. The analyst needs one coherent account of what changed and which conclusions the evidence can actually support.

A useful Tiltwise brief answers:

- Which size/book-to-market styles led or lagged over the declared periods, and whether an improving gap is still negative.
- How supplied holdings and mappings translate into portfolio style exposure, including unclassified weight.
- How those exposures and compatible performance measures differ from a named benchmark.
- What the supplied scenario assumptions imply, and which results remain unknown or conditional.
- What changed since the prior review, where the evidence is thin, and what needs further investigation.

The customer can inspect a number's source and reproduce its calculation before using it in a meeting. A defensible conclusion may be that no material change is established or that missing information prevents a comparison.

## Product and ambition

The service is designed to deliver a research brief, machine-readable evidence, source and calculation manifests, review findings, and an owner release record. A companion report view should make the same evidence easy to inspect; visual presentation cannot add unsupported financial claims.

The analytical ambition is broader than a monthly spread calculator: six-style performance across multiple horizons, supplied portfolio exposure, explicit benchmark differences, and transparent scenario sensitivity. Declared `percent` or `decimal` units and adequate history permit compounding, wealth-based risk and scenarios under that assumption; normalized source bytes do not independently verify units. Distinct `source` mode blocks those unit-dependent calculations. Writers and critics must reconcile `units`, `metrics` and `unavailable`, cover requested findings when present, and preserve assumption and coverage caveats. Missing mappings and publication dates are disclosed rather than guessed.

The operating source is the Kenneth R. French Data Library's six value-weighted monthly size/book-to-market portfolios, with returns declared in percent. The supplied house mandate contains approved allocation, benchmark and scenario assumptions; it is not a record of actual client holdings. Raw provider archives stay private. Deliberately selected factual numeric research extracts and derived briefs may be published with owner approval, provenance, visible declared assumptions and exact scope. This does not establish a provider redistribution licence or authorize unrelated private source publication.

The established foundation is `src/style_snapshot.py`, a standard-library calculator retained from the predecessor prototype. The Tiltwise analytics, controller, skills, and native adapter are included; final operating evidence remains under validation. See the [verification register](verification.md) before describing any service capability as demonstrated. The [dated legacy record](legacy-foundation-2026-12-21.md) preserves earlier evidence.

## Operating model

Python validates inputs, calculates numbers, and enforces workflow gates. An evidence analyst interprets the calculated packet. A writer turns accepted analysis into a customer brief. Two independent critic roles check numerical evidence and research mandate, with fresh contexts for two clean rounds on the same candidate. The owner authorizes delivery of the exact reviewed candidate.

Five reusable skills support the service: `evidence-integrity`, `portfolio-brief`, `independent-review`, `workflow-recovery`, and `improvement-evaluation`. Delivery prompts embed the first three; the others support operations and separately evaluated changes. Genuine `create_session` peers completed both original analyst/writer/review flows with four clean reviews each. The owner withheld release because both briefs falsely treated available declared-percent metrics as blocked; ready and clean reviews did not establish useful delivery. Originals and passes remain preserved. The owner selected a corrected operating version and fresh intakes from the same original request/source, without rewinding state, migrating cases or reusing passes. Fresh correction execution remains pending and stops before release. Peer tools are available and restrictions are instructions, not a sandbox; native launch remains blocked. The [workflow](workflow.md) records these boundaries.

For an existing released export, run `python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD` from the repository root, replacing the date placeholder with its directory. This checks reproduction and manifest/release/trace bindings, not independent host execution or report usefulness. The coordinator reports 30 integrated tests passing, four real invalid-input rejections and independent numerical agreement for both original months. A separate four-output held-out experiment supported exact analyst-only schema alignment, independently evaluated and adopted; neither baseline failed, so no reliability or performance gain is established, and this change does not fix the semantic writer failure. Preliminary archive checks predate the correction. Fresh corrected delivery, release/export, browser inspection and final archive acceptance remain pending in the [verification register](verification.md).

## Mandate and trust

Tiltwise provides research delivery only. It does not place trades, rebalance accounts, promise returns, or decide customer investment actions. The owner controls research scope, source selection, budgets, release, and adoption of reusable system changes.

Customer data, credentials, unrelated private source and live operating state stay private. Public examples use synthetic inputs or deliberately approved factual numeric extracts and derived briefs under the scope above. Financial formulas are standard methods; no market-first or proprietary-formula claim is made. Dates, units, input limitations, and hypothetical assumptions travel with every report so the reader can assess what it means.

The initial success criterion is one useful, reproducible, independently reviewed delivery that can be updated and recovered safely. Wider coverage, additional interfaces, and scale follow evidence that the recurring service works.
