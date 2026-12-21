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

The analytical ambition is broader than a monthly spread calculator: six-style performance across multiple horizons, supplied portfolio exposure, explicit benchmark differences, and transparent scenario sensitivity. Each feature depends on its data contract. Verified return units and sufficient history are prerequisites for compounding. Missing mappings, publication dates, and scenario assumptions are disclosed rather than guessed.

The operating source is the Kenneth R. French Data Library's six value-weighted monthly size/book-to-market portfolios, with returns expressed in percent. The supplied house mandate contains approved allocation, benchmark and scenario assumptions; it is not a record of actual client holdings. Raw provider snapshots stay private, while approved derived research can be explicitly exported.

The established foundation is `src/style_snapshot.py`, a standard-library calculator retained from the predecessor prototype. The Tiltwise analytics, controller, skills, and native adapter are included; final operating evidence remains under validation. See the [verification register](verification.md) before describing any service capability as demonstrated. The [dated legacy record](legacy-foundation-2026-12-21.md) preserves earlier evidence.

## Operating model

Python validates inputs, calculates numbers, and enforces workflow gates. An evidence analyst interprets the calculated packet. A writer turns accepted analysis into a customer brief. Two independent critic roles check numerical evidence and research mandate, with fresh contexts for two clean rounds on the same candidate. The owner authorizes delivery of the exact reviewed candidate.

Five reusable skills support the service: `evidence-integrity`, `portfolio-brief`, `independent-review`, `workflow-recovery`, and `improvement-evaluation`. Delivery prompts embed the first three; the others support operations and separately evaluated changes. Two genuine `create_session` peer analysts returned against exact saved jobs: September's 31 focus IDs were rejected by the unchanged 1–30-entry gate; October's 27 were accepted, identical reacceptance was idempotent, and a writer job was persisted. Traces show saved full-job reads; tools remain available and peer limits are instructions, not enforced read-only access, `tools: []`, native journaling or memoization. Only the native adapter declares `tools: []`; native launch remains blocked and earlier explore attempts failed at zero turns. The [workflow](workflow.md) records controller recovery and handoffs; writer completion, reviews and release remain pending.

For an existing released export, run `python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD` from the repository root, replacing the date placeholder with its directory. This offline check reproduces the source/request/evidence result and validates the manifest and release, candidate, four clean reviews, receipts and jobs. The integration owner reports exact October evidence reproduction, 29 integrated tests passing and successful preliminary company archive checks, including a filename-only privacy scan that does not attest arbitrary secret absence. These checks cannot attest host execution without the actual transcript. Rendered delivery, final archive acceptance and evaluated improvement remain pending in the [verification register](verification.md).

## Mandate and trust

Tiltwise provides research delivery only. It does not place trades, rebalance accounts, promise returns, or decide customer investment actions. The owner controls research scope, source selection, budgets, release, and adoption of reusable system changes.

Customer data, credentials, and live operating state stay private. Public examples use synthetic or expressly authorized redistributable inputs. Financial formulas are standard methods; no market-first or proprietary-formula claim is made. Dates, units, input limitations, and hypothetical assumptions travel with every report so the reader can assess what it means.

The initial success criterion is one useful, reproducible, independently reviewed delivery that can be updated and recovered safely. Wider coverage, additional interfaces, and scale follow evidence that the recurring service works.
