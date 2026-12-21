# StyleScope: Task Brief and Build Contract

**Scope clarification:** The owner has selected StyleScope and clarified that overlap with an elementary notebook calculation is acceptable. StyleScope does not appear in Lectures 1-3; the separate pandas notebook contains the small high-minus-low calculation, not the proposed research service. The earlier conclusion that this required abandoning StyleScope was too strong. See the [154-page lecture application audit](../lecture-application-audit.md). The calculator remains implemented; broader analytics, the agent team, and controller remain proposed.

## 1. Mandate

Build a recurring monthly equity-style monitoring service for student investment-fund analysts. The narrow prototype question is:

> How did high book-to-market portfolios perform against low book-to-market portfolios within the small and big size groups this month, and how did those gaps change from the immediately preceding month?

The deliverable is ultimately a reviewed monthly brief, an interactive dashboard, and their reproducible evidence package. The current calculator covers one six-portfolio input format; it is the foundation, not the intended ceiling.

The proposed broader scope is:

- Compare style performance across multiple monthly horizons and show whether a recent change is persistent or a single-month movement. Return compounding and risk metrics require verified units, conventions, and sufficient observations first.
- Map supplied portfolio weights to documented size/style groups, expose concentration and missing classifications, and compare the portfolio with an explicit benchmark.
- Show transparent sensitivity to declared scenario assumptions, keeping hypothetical results separate from observed returns and forecasts.
- Deliver recurring evidence-linked research with genuine independent agent review, changed-input updates, interruption recovery, and an evaluated reusable improvement.

These capabilities are design goals, not implemented results. Their detailed input contracts and acceptance checks must be specified before changing the tested calculator.

Do not add strategy optimization, live execution, accounts, billing, a database server, or a custom chat application to establish this workflow. They do not address the current customer question.

## 2. Preserved lecture-level sequence

This table is a coarse build sequence, not the requested page-by-page account. The [complete audit](../lecture-application-audit.md) considers all 154 lecture pages and distinguishes existing evidence from proposed work.

| Stage | Lecture method | Concrete work | Exit condition |
| --- | --- | --- | --- |
| 0. Workbench and boundaries | Lecture 1: tools, data, Git, human permission | Separate project folder, concise instructions, ignore rules before commits, honest local Git history | No secrets staged; existing exercises preserved |
| 1. Define and calculate | Lecture 1: source to code to evidence | State the customer question, validate raw CSV, calculate two monthly spreads with deterministic code | Results can be independently recomputed from source rows |
| 2. Make the task reusable | Lecture 2: brief, calculate, verify, inspect, repair, save | This brief, synthetic test fixture, failure checks, reproducible CLI, verification log | One successful rerun and visible failure on invalid input |
| 3. Plan the team | Lecture 3, plan before build | Review role contracts, permissions, state transitions, budgets, and recovery tests | Owner accepts the build contract before long-running agent implementation |
| 4. Build and run | Lecture 3: native host plus controller | GPT Generator/Critic roles, structured returns, deterministic gates, delivery package | Real model-backed delegation is recorded; a reviewed brief is reproducible |
| 5. Recover and update | Lecture 3: checkpoints, reconciliation, repeat work | Pause/resume, interruption simulation, another monthly case, invalidation on changed evidence | No duplicate delivery or reuse of stale review |
| 6. Improve and submit | Lecture 3: Evo; final-project brief | Diagnose one observed weakness, compare baseline/candidate on separate cases, independent review, owner approval, full-history ZIP | Evaluated change and rollback evidence; package works without remote access |

Stages are not interchangeable. A passing calculator is not evidence that the agent team or recovery mechanism works. Saved historical outputs are not fresh model runs.

## 3. Input and output contracts

### Financial input

- UTF-8 CSV, optionally with a byte-order mark.
- Required unique columns: `Date`, `SMALL LoBM`, `ME1 BM2`, `SMALL HiBM`, `BIG LoBM`, `ME2 BM2`, and `BIG HiBM`.
- Dates use `YYYY-MM`; duplicate observation months are invalid. Source order need not determine the result.
- The requested month and its immediately preceding calendar month must both be present. Do not substitute a more distant observation.
- Selected values must be ordinary signed decimal literals, without exponent notation, missing-value tokens, or non-finite values. Blank records are ignored; malformed nonblank records are rejected.
- Additional uniquely named columns may be present but are not used. Preserve raw inputs unchanged.
- Observation dates do not establish when the information was published. Unknown source units stay unknown.

### Foundation evidence packet

Return one JSON object with `schema_version`, `source`, `requested_month`, `previous_month`, `observations`, `spread_changes`, and `limitations`.

`source` records the filename and integrity digest. Each selected observation records its month, physical CSV line, six original values, and small/big high-minus-low spreads. `spread_changes` is current minus previous, by size group. Financial values are decimal strings, not binary floating-point JSON numbers.

The source digest binds the entire file, including later observations. A future row changing that digest does not mean the selected month's numerical values changed. Releasing a report still requires exact version binding.

The first fixture uses synthetic values. Its identity must remain visible in documentation and run evidence. The recorded course replay demonstrates the existing calculation and its notebook provenance; it does not prove that the full StyleScope service exists. Reusing the standard spread formula is acceptable under the clarified scope. The final product still needs a self-contained authorized source with documented units and coverage; the current course CSV does not establish publication timing or units.

### Planned customer delivery

- Standalone HTML brief and a Markdown equivalent, with consistent numbers and periods.
- JSON evidence packet and source manifest.
- Structured agent requests, returns, and Critic findings for the delivered candidate.
- Deterministic check results and a manifest identifying the exact reviewed artifacts.
- Owner approval for that candidate, or an explicit non-release outcome.

Do not generate a PDF until the HTML/Markdown content is verified; PDF is not independently mandatory in the final brief.

## 4. Planned team and permissions

The host supplies actual isolated GPT agent contexts. It must record dispatch and return identities; files merely labelled as agent responses are not proof that delegation ran. Model selection remains host configuration, not a hard-coded credential or provider-specific secret.

| Role | Inputs and knowledge | Outputs | Tools and permissions | Acceptance responsibility |
| --- | --- | --- | --- | --- |
| Owner | Mandate, customer need, release policy | Approved scope, budgets, release or rejection, Evo adoption decision | Human approval; no automated trading authority delegated | Decides product usefulness and investment interpretation |
| Orchestrator | Request, current checkpoint, eligible work | Scoped dispatches and next-step decisions | Host delegation plus controller commands; state changes only through controller | Cannot waive failed gates or approve its own system changes |
| Generator: evidence analyst | Approved raw source and schema, metric definitions | Evidence packet, validation findings, limitations | Read raw inputs, execute deterministic calculation; no raw edits | Reproducible input-to-metric handoff |
| Generator: brief writer | Verified packet, customer brief, report skill | Candidate observations, evidence references, draft report | Write candidate area only; no network research or invented causal explanations | Explain direction and changes without overstating evidence |
| Critic: evidence | Frozen packet, source rows, candidate, numerical rubric | Structured arithmetic, period, source, and unit findings | Read-only review; may execute checks; cannot edit candidate or release | Independently verify material numerical claims |
| Critic: product and controls | Candidate, mandate, limitations, prior findings | Unsupported-claim, scope, update, and approval findings | Fresh read-only context; no builder self-review | Check customer usefulness and research-versus-advice boundaries |

Reusable skills will cover evidence preparation, brief composition, independent review, and recovery. Prompts guide judgment. Python computes financial numbers and enforces hard rules. The main host context coordinates; it is not a substitute for specialist returns.

```mermaid
flowchart TD
    O[Owner: mandate and limits] --> H[Orchestrator]
    H --> A[Evidence analyst]
    A --> C[Python: validate and calculate]
    C --> G{Evidence gate}
    G -->|Pass| W[Brief writer]
    G -->|Fail| X[Explicit blocked outcome]
    W --> F[Freeze candidate and evidence identities]
    F --> N[Evidence Critic]
    F --> P[Product and controls Critic]
    N --> R{Controller: review coverage and findings}
    P --> R
    R -->|Repair within budget| W
    R -->|Clean required reviews| U[Owner reviews exact candidate]
    R -->|Budget exhausted| X
    U -->|Approve| D[Immutable delivery package]
    D --> E[Evaluate one reusable improvement]
    E --> V[Independent evaluation and owner adoption]
```

The distinct Critic roles may run in parallel because they receive the same frozen candidate. Drafting depends on verified evidence; delivery depends on all reviews and owner approval. A changed draft or evidence version invalidates earlier acceptance. This team is an unimplemented proposal: Lecture 3 page 10 favors the smallest team with a real benefit. Justify the roles against StyleScope's research and review needs rather than building this diagram merely to match the reference example.

## 5. Proposed controller rules for review

- One controller owns durable state. Every change checks the expected revision and writes an atomic checkpoint under a single-writer lock.
- Normal progression: `created -> inputs_verified -> candidate_ready -> reviewing -> awaiting_owner -> released`.
- Findings route to `changes_requested`, then a new candidate. `blocked`, `cancelled`, and `exhausted` are explicit non-success outcomes.
- Pausing preserves `resume_from`. After interruption, reconcile pending dispatches and returned artifacts before resuming. Quarantine duplicate, stale, or identity-mismatched returns.
- Freeze input identity, run ID, candidate ID, role request IDs, engine version, and artifact identities. A report cannot inherit approval from another version.
- Consider QT's reference idea of two clean full review rounds on the same candidate. Each round includes both Critic roles in fresh contexts. A candidate edit resets the clean-review count. This is a reference policy choice, not a final-brief requirement; StyleScope's contract must justify its own review depth and cost.
- Proposed bounds: at most two repair cycles and six full review rounds per run. An initial failed review, a repair, and two clean reviews need at least three rounds. Budget exhaustion never becomes approval.
- New month or changed evidence is an explicit update case, not silent mutation of an accepted delivery. Duplicate triggers must not cause duplicate customer deliveries.
- Release requires a human approval naming the frozen candidate. Evo adoption requires a separate human approval; a good monthly brief does not authorize changing the system.
- Never place credentials in state or logs. Retain sanitized, selected run evidence under version control; disposable state and logs remain ignored.

These rules are a proposed implementation contract, not a claim that the controller exists. Host integration and actual permission enforcement must be verified in the selected GPT environment before claiming the lecture's agent workflow has been reproduced.

## 6. Verification and acceptance demonstrations

### Financial foundation

1. Recompute both months and both size groups from hand-constructed values.
2. Include a negative spread that increases but remains negative; prevent the interpretation that value won.
3. Verify a year boundary uses the previous December, not a prior available row.
4. Add extreme future observations and confirm selected numerical results do not change.
5. Reject missing months, duplicate dates, duplicate/missing columns, malformed rows, invalid dates, and invalid selected numbers.
6. Check repeated successful CLI invocations produce identical JSON and invalid CLI input produces nonzero exit, stderr, and empty stdout.
7. Preserve the already executed course-data replay and independent source-row check with their unknown-unit/publication-time caveat. This historical check verifies the calculation, not the broader proposed research service or the novelty of its formula.

### Agent and long-running workflow

1. Run actual GPT specialists, retain their dispatch identities and returns, and deliver one owner-approved brief.
2. Inject an unsupported statement and demonstrate Critic rejection and a bounded repair, not a scripted automatic PASS.
3. Demonstrate planned pause/resume and interruption before a return is committed; reconcile without repeating completed work.
4. Change a draft after review and demonstrate that its stale approval is rejected.
5. Run another month and a changed-input update; verify correct invalidation and duplicate-trigger handling.
6. Hit a repair/review cap and demonstrate a non-release terminal outcome.

### One Evo round

Record an actual observed weakness, a scoped candidate change, baseline/candidate results on development and reserved cases, independent review, and owner adoption or rejection. Keep acceptance criteria fixed, version the adopted change, and show how to roll back. Do not invent a defect, improvement, review, or model execution for presentation.

## 7. Final submission checklist

- Confirm student name, student ID, deadline, and any subsequent instructor clarifications.
- Include company brief, annotated workflow diagram, role/tool/permission contracts, prompts, skills, configuration examples, implementation, and inputs/outputs.
- Document commands, dependencies, limitations, verification, update, recovery, and Evo evidence. Clearly separate replay from fresh model execution.
- Preserve genuine development commits and the complete non-shallow local Git history. Resolve upstream synchronization without overwriting either existing history.
- Follow the [Git workflow](../git-workflow.md): work on `final-project`, stage exact task files, commit checked work, push without force, and verify the remote object ID. Keep existing upstream branches unchanged.
- Verify a self-contained input and saved evidence package can be reviewed offline. Fresh model runs may require the reviewer's own host access; say so explicitly.
- Commit final changes, inspect tracked content and history for secrets, then create `studentID-aic.zip` including the actual `.git` directory.
- Inspect the extracted archive in a separate directory and rerun the documented offline checks before submission.
