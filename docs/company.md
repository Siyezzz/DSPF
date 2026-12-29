# Tiltwise

**Understand the tilt. Show the evidence.**

Tiltwise is a specialised portfolio research prototype for independent investment teams and advisers that need clear, repeatable reviews of equity-style exposure and performance. It combines deterministic financial calculations with model-assisted interpretation and independent challenge. Its promise is inspectable research, not prediction or investment returns.

## Customer and usefulness

The primary customer is a portfolio analyst preparing a recurring investment review for a small asset manager, advisory research team, or investment committee. The current prototype accepts returns and explicit weights for six size/book-to-market sleeves, a benchmark allocation and scenario assumptions. The analyst needs one coherent account of what changed and which conclusions the evidence can actually support.

A useful Tiltwise brief answers:

- Which size/book-to-market styles led or lagged over the declared periods, and whether an improving gap is still negative.
- How the supplied six-sleeve allocation translates into small/big and value/growth/middle exposure and concentration.
- How those exposures and compatible performance measures differ from a named benchmark.
- What the supplied scenario assumptions imply, and which results remain unknown or conditional.
- What changed since the prior review, where the evidence is thin, and what needs further investigation.

The customer can inspect a number's source and reproduce its calculation before using it in a meeting. A defensible conclusion may be that no material change is established or that missing information prevents a comparison.

## Product and ambition

The service delivers a research brief, machine-readable evidence, source and calculation identities, review findings, and an owner release record. A responsive browser rendition makes the same evidence easy to inspect; visual presentation cannot add unsupported financial claims. The [accepted September and October reports](evidence/released/README.md) demonstrate two observation periods using disclosed house assumptions.

The analytical scope includes one-, three- and twelve-month returns, supplied six-sleeve exposure, benchmark differences, concentration, historical volatility/drawdown and conditional scenario sensitivity. Declared `percent` or `decimal` units and adequate history permit compounding, wealth-based risk and scenarios under that assumption; normalized source bytes do not independently verify units. Distinct `source` mode blocks those unit-dependent calculations. Writers and critics reconcile `units`, `metrics` and `unavailable`, cover requested findings when present, and preserve assumption and coverage caveats. Arbitrary security holdings, inferred classifications and unclassified-weight mapping are outside this implementation; missing sleeve names or invalid weights are rejected.

The operating source is the Kenneth R. French Data Library's six value-weighted monthly size/book-to-market portfolios, with returns declared in percent. The supplied house mandate contains approved allocation, benchmark and scenario assumptions; it is not a record of actual client holdings. Raw provider archives stay private. Deliberately selected factual numeric research extracts and derived briefs may be published with owner approval, provenance, visible declared assumptions and exact scope. This does not establish a provider redistribution licence or authorize unrelated private source publication.

The six-series calculation foundation is `src/style_snapshot.py`, a standard-library spread calculator. The current service also uses `src/analytics.py` for portfolio metrics and `src/tiltwise.py` for research workflow and release controls. Current releases and execution evidence are summarized in the [verification register](verification.md) and [release history](evidence/corrected-research.md).

## Operating model

Python validates inputs, calculates numbers, and enforces workflow gates. An evidence analyst interprets the calculated packet. A writer turns accepted analysis into a customer brief. Two independent critic roles check numerical evidence and research mandate, with fresh contexts for two clean rounds on the same candidate. The owner authorizes delivery of the exact reviewed candidate.

Five reusable skills support the service: `evidence-integrity`, `portfolio-brief`, `independent-review`, `workflow-recovery`, and `improvement-evaluation`. Delivery prompts embed the first three; the others support operations and separately evaluated changes. The first two drafts reached ready but falsely blocked available metrics, a defect missed by all critics. The owner held those originals and required fresh intakes, roles and reviews under corrected instructions. Both replacements were substantively inspected and released on 24 December. [Actual provenance](evidence/corrected-research.md) preserves the failure, correction and interrupted-output recovery. Peer tools are available and restrictions are instructions, not a sandbox; native launch remains blocked. The [workflow](workflow.md) records these boundaries.

For a complete released export, run `python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD` from the repository root, replacing the date placeholder with its directory. Both actual private exports passed; the public report selection deliberately omits full source and private trace and is not a complete export. All 38 tests passed from a verified full-history extraction. A separate four-output held-out experiment supported exact analyst-only schema alignment, independently evaluated and adopted; neither baseline failed, so no reliability or performance gain is established. Integrity checks, genuine execution and research usefulness remain separate acceptance questions.

## Mandate and trust

Tiltwise provides research delivery only. It does not place trades, rebalance accounts, promise returns, or decide customer investment actions. The owner controls research scope, source selection, budgets, release, and adoption of reusable system changes.

Customer data, credentials, unrelated private source and live operating state stay private. Public examples use synthetic inputs or deliberately approved factual numeric extracts and derived briefs under the scope above. Financial formulas are standard methods; no market-first or proprietary-formula claim is made. Dates, units, input limitations, and hypothetical assumptions travel with every report so the reader can assess what it means.

The initial acceptance target was a useful, traceable, independently reviewed delivery with preserved update and recovery evidence. Two released periods meet that bounded prototype target. No customer adoption, live operation, comparative research-quality gain or production-scale reliability has been measured.
