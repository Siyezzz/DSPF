# Research workflow and role contracts

This is Tiltwise's operating contract. Two corrected monthly cases were released on 24 December after genuine separate-role execution and substantive owner inspection. The first drafts and their missed-review defect remain preserved in the [execution record](evidence/corrected-research.md). The [verification register](verification.md) records current results. Ready state and clean reviews alone do not establish usefulness or authorize release.

## Annotated workflow

```mermaid
flowchart TD
    O[Owner: scope, source permission, research-only mandate] --> I[Intake: validate request and persist run]
    I --> C[Python analytics: validate inputs, calculate, bind evidence]
    C --> G{Evidence and unit gates}
    G -->|Invalid input| B[Blocked: explicit reason, no release]
    G -->|Eligible evidence| A[Analyst: interpret deterministic evidence]
    A --> W[Writer: claims cite evidence; limitations visible]
    W --> F[Freeze candidate and evidence identities]
    F --> E1[Round 1 evidence critic: fresh context]
    E1 -->|Pass| M1[Round 1 controls critic: fresh context]
    M1 -->|Pass| E2[Round 2 evidence critic: fresh context]
    E2 -->|Pass| M2[Round 2 controls critic: fresh context]
    M2 -->|Pass| R{Controller: exact candidate has four clean returns?}
    E1 -->|Revise| V
    M1 -->|Revise| V
    E2 -->|Revise| V
    M2 -->|Revise| V
    V[Record findings; invalidate prior candidate reviews] --> K{Candidate cap reached?}
    K -->|No| W
    K -->|Yes| B
    R -->|Identity mismatch| B
    R -->|Both pass two clean rounds on the same candidate| Y[Ready: awaiting owner release]
    Y --> H{Owner authorizes exact research delivery}
    H -->|Authorized| D[Release: report, evidence, reviews, manifest]
    H -->|Withheld: preserve ready state| Y
    H -. Correction authorized: preserve originals and require fresh reviews .-> U
    I -. Persist every accepted transition .-> S[(Durable run state)]
    R -. Persist accepted returns and remaining budget .-> S
    S --> N[Recovery: reconcile identities and accepted work]
    N -. Resume only if paused .-> T[Read next saved eligible job; do not restart intake]
    D --> U[New period, revised source or approved operating version: fresh intake]
    U --> I
    D --> Q[Evaluate observed weakness; separate adoption decision]
    O -. Evaluate before release when needed .-> Q
```

Solid arrows show delivery dependencies. The critics receive the same frozen candidate in separate contexts. The current controller dispatches them in order: evidence critic, controls critic, then a second clean round of both. A revised candidate restarts review at round one. At most three candidate versions are allowed; a revision request at the cap blocks the run. Dashed arrows describe persistence, recovery or separately authorized correction/evaluation. Resume reconciles the saved stage and continues there. A held case requiring a changed operating version instead needs fresh intake; completed work and passes remain with the original case.

## Role contracts

Five reusable resources are included: [evidence-integrity](../.github/skills/evidence-integrity/SKILL.md), [portfolio-brief](../.github/skills/portfolio-brief/SKILL.md), [independent-review](../.github/skills/independent-review/SKILL.md), [workflow-recovery](../.github/skills/workflow-recovery/SKILL.md), and [improvement-evaluation](../.github/skills/improvement-evaluation/SKILL.md). The controller embeds the first three in delivery jobs: analyst, writer, and both critics respectively. Recovery and improvement instructions support operations/evaluation work; they are not automatically run on every delivery. All roles use only approved sources. A role request states the run/task identity, evidence identity, expected output, and applicable budget.

| Role | Inputs | Outputs | Tools | Skills | Sources and knowledge | Permissions and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Owner | Research need, source permissions, candidate, reviews and limitations | Scope, budgets, exact-artifact release decision, separate change-adoption decision | Human review; controller release interface | Research framing and acceptance | Customer mandate, approved definitions, final evidence | Authorizes research delivery only; no trading authority delegated |
| Orchestrator | Request, persisted status, eligible next task, specialist returns | Scoped dispatches and reconciled progress | Host delegation; CLI intake/status/next/accept/resume | Coordination and recovery | Current workflow, role instructions, run manifest | State changes through controller; cannot waive gates or author critic acceptance |
| Deterministic engine/controller | Validated raw input, units, portfolio/benchmark/scenario definitions, typed role returns | Numerical packet, identities, task eligibility, budgets, state and release manifest | Standard-library Python and local approved files | Validation, calculation and durable transitions | Source schema, metric definitions, current implementation version | No model judgment; reject unsupported operations; never place trades |
| Analyst (`analyst`) | Approved request, computed packet, source manifest and limits | Findings linked to exact evidence; 1–30 focus metric IDs, missingness and interpretation limits | Peer reads saved full job; tools remain available | `evidence-integrity` | Six-style definitions, observation periods, declared units and limits | Cannot replace calculations with estimates, change raw inputs or approve own work |
| Brief writer (`writer`) | Accepted analysis, frozen evidence, customer question and report contract | Candidate covering requested available findings with traceable material claims | Peer reads saved full job; tools remain available | `portfolio-brief` | Analyst findings, `units`, `metrics`, `unavailable`, coverage and report structure | No false blocking claims, fabricated numbers or external facts; preserve assumptions; no release permission |
| Evidence critic (`evidence-critic`) | Frozen candidate and evidence, material-claim list and numeric rubric | Structured findings and acceptance/rejection for exact identities | Independent peer reads saved full job; tools remain available | `independent-review` | Numerical registry, declared units, availability, periods and source limitations | Challenge false blocks and omitted requested available findings; cannot edit candidate, change gates or release |
| Controls critic (`controls-critic`) | Same frozen candidate, owner mandate, limitations and prior findings | Structured usefulness, unsupported-claim and scope findings | Independent peer reads saved full job; tools remain available | `independent-review` | Company contract, requested coverage, declared assumptions and research-only authority | Separate context; also challenge material evidence errors; cannot edit or approve another version |
| Operations, when needed | Saved status, dispatches, returns, lock/process observations and failure | Reconciled next action or explicit non-release reason | Supplied observations; controller operations performed by orchestrator | `workflow-recovery` | Persisted case and operating-version identities | Cannot invent missing results, bypass gates or clear a live writer's lock |
| Improvement evaluator, when needed | Observed weakness, fixed criteria, baseline/candidate outputs and versions | Independent comparison, adopt/retain recommendation and rollback evidence | Supplied comparison observations; separate context with actual tools recorded | `improvement-evaluation` | Reserved cases, current acceptance policy | Cannot silently change live rules or adopt its own work; owner decides adoption |

Operations and evaluation are occasional responsibilities, not extra mandatory agents on every customer run. Skills guide behavior. Python supplies arithmetic and hard gates. The owner supplies consequential authorization. Peers read the saved full job and follow instructions limiting work to its supplied evidence; tools remain available. Record actual tool availability and use. This route has no enforced read-only access, `tools: []`, native journaling or native memoization. Only the native adapter declares `tools: []`; controller persistence belongs to Python.

## Commands and handoffs

The controller derives `required_claim_ids` from the frozen metric registry: every available requested horizon and named scenario must include portfolio, benchmark and active results, and available drawdown and annualized volatility must cover both allocations. The analytics registry contains only requested horizon/scenario families. Entries recorded only in `unavailable` are excluded; the writer and critics still explain their reasons and assess qualitative accuracy. Exposure, concentration, monthly and observation claims remain optional. Each job carries the exact required IDs, and writer acceptance rejects omissions before saving a receipt or candidate. Claims retain exact value strings and unique IDs. The schema requires at least the greater of three or the required count, and permits at most the greater of twenty-four or the required count, so a valid request with many scenarios remains expressible. This gate checks coverage, not interpretation or the truth of prose; independent review and owner inspection remain necessary.

The CLI contract is `python .\src\tiltwise.py` with `intake REQUEST.json`, `status RUN`, `next RUN`, `accept RUN RECEIPT.json`, `pause RUN`, `resume RUN`, `release RUN --owner NAME`, `export RUN DEST`, and `package --output ZIP`. Actual check results belong in the verification register.

| Request field | Contract |
| --- | --- |
| `source` | Approved CSV path resolved relative to the request JSON file |
| `month` | Requested observation month in `YYYY-MM` form |
| `units` | Declared `percent` or `decimal` permits compounding, wealth risk and scenarios under that assumption and adequate history; distinct `source` mode preserves unknown units and blocks those calculations |
| `source_label`, `source_url`, `retrieved_at` | Declared provenance; retrieval time does not by itself establish historical availability |
| `portfolio`, `benchmark` | Explicit six-sleeve decimal-string weight mappings, each summing to one; no silent normalization |
| `horizons` | Requested monthly horizons, such as `[1, 3, 12]`; each requires adequate eligible history |
| `scenarios` | Named assumptions, each with `name` and `shocks`; results remain conditional |
| `customer`, `title` | Intended research audience and report title; public examples must not disclose private identities |

The delivered validator and examples govern field behavior and exact sleeve/shock keys. The current analytics reads the documented request fields; it does not enforce a closed top-level request schema. Scenario objects, six-sleeve mappings and model-return schemas reject unknown fields. Invalid supported values, missing data and invalid weights fail explicitly. Arbitrary security classification or unclassified-weight mapping is not implemented.

Normalized source bytes do not independently verify a unit declaration. Read `units`, `metrics` and `unavailable` together: a caveat about that declaration does not make an already computed metric unavailable. Writers must address requested horizon, risk and scenario findings when present and explain recorded reasons when absent. Both critics must challenge false blocking claims and omitted requested coverage while retaining assumption, history and conditional-scenario limitations.

The current operating example is `examples/mandate.json`. It points to the private normalized Kenneth R. French source, declares percent units and October 2026 as the review month, requests 1-, 3-, and 12-month horizons, and supplies approved house allocation/benchmark weights and named shocks. Those weights and scenarios are assumptions, not client holdings or observed scenario outcomes. Acquisition uses `python .\src\acquire.py .\.tiltwise\sources\current` once for a new destination; later snapshots need a new private directory and an updated request. Provider missing tokens `-99.99` and `-999` are invalid inputs, not extreme returns.

1. **Intake:** validate the request and approved inputs, persist their identities, calculate eligible evidence, and return a run reference. Reject unsupported units or missing data for metrics that require them.
2. **Dispatch:** ask for the next eligible task. Send its frozen instructions and allowed artifacts to a fresh separate host context. Persist dispatch identity; a prepared response file is not proof of delegation. Peer context separation does not enforce a tool sandbox.
3. **Accept:** submit the structured return. Validate role/task/run identities, source/evidence binding, candidate binding where applicable, schema and permitted claims before advancing state. A rejected return must not silently mutate accepted work.
4. **Review:** freeze the writer's candidate. Dispatch both critics independently against it. Findings produce a new candidate only within the persisted revision budget; all required reviews must then apply to the new candidate.
5. **Release:** when ready and substantively accepted by the owner, record authorization for the exact candidate and create its delivery manifest. The owner can withhold release despite clean critic returns. A supplied owner name is an approval record, not authentication by itself. No command is authorized to execute trades.

Each saved job contains its exact prompt, output schema and binding identities. Do not invent successful receipts to satisfy a gate. Use the reusable skills for their stated responsibilities and retain task-scoped evidence of their use; merely including five files is not execution evidence.

## Manual host I/O recipe

The operating fallback uses host `create_session` peer contexts on the current supported provider without a model override, preserving the controller's exact saved jobs. Twelve distinct corrected-role contexts completed the two released cases; actual saved-job reads and full response bytes were reconciled. Tools remain available, with instruction restrictions rather than a sandbox. At that time native launch was unavailable and two earlier explore attempts failed at zero turns with HTTP 400, `The requested model is not supported.`, producing no output. The later project-root native probe is recorded below. The orchestrator executes controller commands and writes receipts.

1. **Read and dispatch.** Set the run path returned by intake, check status, and request the eligible job:

```powershell
$run = (Resolve-Path '.\.tiltwise\runs\RUN_ID_FROM_INTAKE').Path
python .\src\tiltwise.py status $run
if ($LASTEXITCODE -ne 0) { throw 'Run status verification failed' }
$dispatch = python .\src\tiltwise.py next $run | ConvertFrom-Json
if ($LASTEXITCODE -ne 0) { throw 'Controller dispatch failed' }
if ($null -eq $dispatch.job) { throw ('No eligible job: ' + $dispatch.state) }
$job = $dispatch.job
$jobPath = Join-Path $run ('jobs\' + $job.job_id + '.json')
```

`next` persists the job at `$jobPath`. Dispatch through `create_session` to a new peer context using the current provider without a model override. Have the peer read the saved full job, follow its `prompt` unchanged and use its `schema` unchanged as the output contract. Label the dispatch with `job_id`. If the host has no schema parameter, retain the schema as the job's required output contract without claiming host-side enforcement. The controller validates the returned object. Each critic call, including each clean round, uses a separate context. Do not reuse the analyst or writer as a critic.

2. **Retain actual host observations.** Record the coordinating session/run reference, actual peer context ID, exposed tool names, raw output and actual tool use, including the saved full-job read. The role limits are instructions; tools remain available. Do not claim enforced read-only access, an empty tool set, native journaling or native memoization. Missing, failed or partial output is not an accepted return.

3. **Build the receipt.** Save only the actual returned structured output, without editing its judgments or values, as `agent-output-JOB_ID.json` inside the private run directory. Set `$hostRunReference`, `$agentId`, and `$actualToolNames` from the actual peer/session reference, peer context ID and observed tool availability. For the released corrected cases, `workflow_run_id` is the actual peer-chat reference; it is not a native SDK workflow ID. Preserve the coordinating reference separately if available. Assemble the controller envelope from the saved job:

```powershell
$outputPath = Join-Path $run ('agent-output-' + $job.job_id + '.json')
$receipt = [ordered]@{
    run_id = $job.run_id
    job_id = $job.job_id
    role = $job.role
    evidence_sha256 = $job.evidence_sha256
    candidate_sha256 = $job.candidate_sha256
    host = [ordered]@{
        workflow_run_id = $hostRunReference
        agent_label = $job.job_id
        route = 'create-session-peer'
        agent_id = $agentId
        tool_availability = @($actualToolNames)
        tool_use_requested = $true
    }
    output = Get-Content -LiteralPath $outputPath -Raw | ConvertFrom-Json
}
$receiptPath = Join-Path $run ('receipt-' + $job.job_id + '.json')
[System.IO.File]::WriteAllText(
    $receiptPath,
    ($receipt | ConvertTo-Json -Depth 100),
    [System.Text.UTF8Encoding]::new($false)
)
python .\src\tiltwise.py accept $run $receiptPath
if ($LASTEXITCODE -ne 0) { throw 'Receipt rejected; inspect the error and saved dispatch' }
```

UTF-8 without a byte-order mark is used for the receipt. Here `tool_use_requested` records the requested saved-job read; retain the actual tool trace separately. The controller checks provenance fields and job/evidence/candidate binding; corroboration of real distinct agents comes from retained host observations. An agent ID in JSON alone does not establish independent execution. A rejected output remains a failed handoff: preserve it and request a genuine corrected response against the same eligible job rather than editing it to force acceptance.

4. **Continue or recover.** Read status after acceptance and call `next` again for the next eligible role. `ready` means both critics passed two full rounds on the same candidate, awaiting owner release; it proves neither substantive correctness nor release. `blocked` means no delivery. To pause deliberately and resume later:

```powershell
python .\src\tiltwise.py pause $run
python .\src\tiltwise.py status $run
python .\src\tiltwise.py resume $run
python .\src\tiltwise.py next $run
```

Use `resume` only when status is `paused`. After an ordinary host interruption with controller status still `working`, request `next` directly: it returns the existing pending dispatch. Reconcile any actual saved return before launching another context. Reaccepting the exact previously accepted receipt is idempotent; a conflicting receipt for that job is rejected. A dead-process lock requires the explicit `unlock RUN --confirmed-dead-pid PID` recovery command after checking its recorded owner; never remove a live process's lock.

Preserved earlier handoffs include October's resume from paused revision 3 to working revision 4 with analyst job `9ce8633050c58b49f4828148` and evidence unchanged, its accepted 27-ID return and idempotent repeat, and writer job `76ce259fb9bd0f5fc67456c3`. September's initial 31-ID return failed `focus_metrics must be a list with 1 to 30 entries`, preserving pending job `22d3e36eade3fbe6619d9445`; the rejection and output remain historical evidence.

Both originals subsequently completed genuine writers and four clean reviews: September `8369e8b330f27f2c16f61e60` reached ready revision 13; October `fc95099f00b96b1dab79aeff` reached ready revision 15. Both writers falsely blocked computed horizons, risk and scenarios despite `units=percent` and `unavailable=[]`; the owner withheld release. The correction used a new operating version and fresh intakes from the same original requests/source, without state rewind, migration or pass reuse. Both replacements later passed substantive owner inspection and were released. The [lineage and provenance record](evidence/corrected-research.md) identifies all replacements and fresh contexts.

5. **Release separately.** Once ready and authorized, use `release RUN --owner NAME`, then `export RUN DEST` to a new destination. The manual host agent has no release authority. Export and packaging are distinct operations with their own verification checks.

## Native host adapter and current limitation

The adapter defines `tiltwise-deliver`, `qt-evolve`, the QT commands and tools documented below, and the existing `tiltwise_run`, `tiltwise_resume`, `tiltwise_status` interfaces. Its workflow-owned roles use `infer: false` and `tools: []`; it invokes the saved role prompt and output schema, and sends actual results through the same controller `accept` gate. It provides no release or export tool. A host checkpoint after the analyst is distinct from controller `pause`.

The outer workspace's session-wrapper path is rejected before Node. A separate owning session at the actual repository root successfully discovered the project extension and started Node, exposing a concrete startup error: extension connections reject `skills.directories`. The adapter no longer tries to change the owning session's skill-discovery directories; the controller embeds the exact version-bound skill text in every job, and the owner host handles normal project skill discovery. A post-fix reload reached ready/running, exposed all six tools, and executed the native status tool against an actual terminal controller case. Host workflow history was empty during that registration check.

One subsequent actual `qt_start` dispatched an analyst and writer. The analyst's structured output was accepted; the host cancelled the writer and reported its workflow timeout. The next controller status reconciled total elapsed exhaustion, preserving the pending writer with no candidate or reviews. Host accounting recorded 32,348,356 active milliseconds despite a declared 3,600-second ceiling; the cause of the delayed termination is not established. The [verification record](verification.md#actual-native-delivery) binds the observed identities and limits. This verifies partial native model execution, not a complete native delivery, recovery, deadline accuracy or enforced isolation. The genuine historical peer workflows above use a different route with tools available and instruction limits.

## Durable operation and recovery

### QT runtime

`python .\src\tiltwise.py qt-start REQUEST.json` creates a QT-enabled case using the frozen `workflow_policy` in `company.json`. It deduplicates the request/source/version/policy identity. Use `--parent RELEASED_RUN` for a linked update; unchanged information returns the verified parent, and repeated changed triggers return the same child. Parent files and reviews are preserved.

`next RUN` saves the eligible job. Read its authoritative revision with `status RUN`, then call `qt-begin RUN --expected-revision REVISION --workflow-run-id HOST_ID` before model dispatch. Use the returned `dispatch_label` as the host agent label, and include its `attempt_id` and `expected_revision` in the receipt. The recorded native workflow owns that attempt. Exact accepted repeats remain idempotent. Stale, invalid and conflicting returns are saved privately under `quarantine` and cannot charge an unrelated current attempt. Use `qt-fail RUN --expected-revision REVISION --attempt-id ID --reason TEXT` only for an observed failed dispatch. Each pending job permits the configured number of attempts; timeout reconciliation preserves the job and invalidates the expired attempt.

QT defaults are a ten-minute task wait, one-hour total elapsed time and three attempts per task. Wall-clock time includes pauses and process downtime. Python checks limits at controller transitions and does not preempt a model process; the adapter separately requests host timeouts. Exhaustion records an explicit blocked outcome. Pause requires a safe boundary without a running attempt. `cancel RUN --reason TEXT` is terminal, distinct from pause, and preserves pending evidence; it cannot cancel an already released delivery or authorize release. Old non-QT cases retain their original receipt contract.

### Evidence-bound evolution

Run `python src/qt_evolution.py capture PLAN.json` with explicit absolute research run directories and a separate proposal checkout. The plan must provide `issue`, `hypothesis`, `change`, `proposal_root`, `proposer_context_id`, `rollback_condition`, `signals`, `cases`, `criteria` and `conditions`. Each signal contains `run_dir` and `observation`. Each case contains a unique `case_id`, a `split` of `development`, `reserved` or `regression`, `run_dir`, and one of the four research `role` values. All three splits are required. Cases with identical source bytes and analytical mandates are duplicates even if their descriptive source labels differ. Reserved evidence cannot be reused in another comparison.

Criteria are `minimum_improved_cases` and `maximum_elapsed_ratio`; every candidate case must pass its frozen validator and no case may exceed the declared elapsed ratio. Conditions are `model_policy: "same-host-default"` and `task_wait_seconds` from 1 to 1800. Baseline and candidate sides must use the same native workflow. One recorded attempt per side and case prevents selective retries. These gates measure structured completeness and observed elapsed cost; independent review must additionally assess substantive quality and the limits of any improvement claim.

Capture freezes both complete operating packages, source issue identities, case inputs and criteria under ignored `.tiltwise/evolution/` and `.tiltwise/packages/`. `job EVOLUTION CASE baseline|candidate` executes the selected frozen prompt builder; `record EVOLUTION RECEIPT.json` executes that side's frozen validator and preserves actual returns and errors. `review-job EVOLUTION` supplies exact changes, evidence and all outcomes to a distinct evaluator; `review EVOLUTION RECEIPT.json` stores its recommendation. Host identifiers are caller-supplied provenance and require comparison with the actual host transcript; integrity hashes do not attest model execution.

The current executable comparison supports changes to the bundled skills and role profiles. It rejects changes to executable code, dispatch code and company policy: those need a separate engineering evaluation that actually executes the affected behavior. A prompt comparison cannot validate a financial formula or a replacement controller. This boundary also keeps the numerical and acceptance criteria identical on both sides.

After independent review, `adopt`, `retain` or `rollback` require `--owner` and `--reason`. Adoption installs only the exact evaluated package when all declared gates and the clean independent recommendation pass. An installation marker blocks intake and recovery after an interrupted replacement; rollback restores and verifies the complete baseline. Old unfinished runs block on a version mismatch and become recoverable when their exact version is restored. Released research stays immutable. The active-package record is informational; each new intake still resolves and hashes its actual installed operating files. Reload the extension after adoption or rollback before dispatching new work. Controller tests use explicitly constructed returns and do not establish improved model behavior.

### Copilot commands and tools

The Copilot SDK port registers `/qt:start` and `/qt:evo`, schema-bound `qt_start`, `qt_evo`, `qt_cancel` tools, and the existing `tiltwise_*` tools. It is the Tiltwise portfolio workflow, not the Kimi momentum example. On Windows it explicitly launches `py -3.14`; on other systems it uses `python3`. `TILTWISE_PYTHON` can select a verified executable before host launch. The validated interpreter is Python 3.14.3; this machine's default `python` resolves to an older, incompatible runtime and is not used by the Windows adapter. Loading performs a controller version check and records the operating package identity. A mismatched loaded package blocks new dispatch and requires extension reload.

Each slash command accepts one JSON object. Start selects exactly one `request_file`, `run_dir` or `workflow_run_id`; `parent_run_dir` is valid only with a request. Relative request and plan paths resolve inside this project. An external project is identified explicitly inside the evolution plan, never inferred from the command's working directory.

```text
/qt:start {"request_file":".tiltwise\\request.json"}
/qt:start {"workflow_run_id":"RECORDED_NATIVE_WORKFLOW_ID"}
/qt:evo {"action":"capture","plan_file":".tiltwise\\improvement-plan.json"}
/qt:evo {"action":"evaluate","evolution_dir":".tiltwise\\evolution\\RECORDED_EVOLUTION_ID"}
```

QT dispatch stores the native workflow identity, a unique attempt label, expected controller revision and deadline before calling the model. A competing workflow cannot take an active attempt. Resume its recorded workflow to reuse its journal; a timed-out attempt gets a different label so its output cannot be silently reused for a retry. Invalid structured returns are preserved privately. The host receives per-agent timeout requests and a workflow active-execution ceiling; Python separately enforces total wall-clock time including pauses and downtime. Native timeout cancellation can have cleanup latency. Controller time checks do not preempt arbitrary Python or model processes.

When `qt_start` creates or continues a controller, or `tiltwise_run` invokes one explicitly, its settled response includes `run_dir`, `run_id`, the native outcome and a fresh authoritative `controller` status. An errored, halted or cancelled host outcome closes only its own still-active attempt through the revision-bound failure gate; status reconciliation takes priority if its deadline has already expired. Controller reconciliation errors remain explicit alongside the original native outcome. This does not turn host cancellation into terminal user cancellation or preempt a stalled host. The workflow-ID-only resume interfaces retain their native envelope; use the saved controller directory for explicit status inspection.

`qt_cancel` requires `run_dir` and a reason, first makes the controller terminal, then requests cancellation of recorded native workflows. An optional workflow ID must belong to that controller. Any host cancellation error is returned explicitly while the controller remains cancelled. `/qt:evo` exposes `capture`, `status`, `evaluate`, `adopt`, `retain` and `rollback`; decisions require explicit owner authority and a reason. Evaluation uses matched host-default model settings and retained native steps, then a fresh independent evaluator. It never releases research or adopts a proposal automatically. An external timer or watcher must explicitly invoke the runner; no background scheduler is installed.

Run the adapter contract check with `node --test tests/qt_extension.test.mjs` after setting `TILTWISE_PYTHON`. It loads an explicitly constructed fake SDK host and executes the real Python controller in a temporary copy. It verifies registration, parsing, failed-return retry, ready-state deduplication, pause/resume, cancellation, terminal-outcome reconciliation and matched evolution. These tests alone do not establish native extension launch, real model execution, nested specialist teams, or improved model behavior. The six bundled company roles remain separate contexts with tool access disabled in the native definitions; nested Generator/Critic teams from the Kimi reference are not implemented by this port.

### Authoritative recovery

The controller is the authority for state transitions. It must persist run identity, implementation/schema version, input and evidence identities, candidate identity, accepted/pending tasks, remaining revision budget, review findings, and release state. Atomic persistence and concurrent-writer behavior require validation, not a documentation claim.

Intake binds `operating_version` to the analytics, shared source parser, controller, QT runtime and evolution controller, delivery verifier, `company.json`, native adapter, all six agent profiles, and all five skills. Changes to a role profile or a calculation dependency therefore invalidate an active run just as a controller or skill change does. Text hashes normalize checkout line endings. An active run rejects an operating-version change with an explicit new-intake error; start a new case instead of altering state or reusing its reviews. Restoring the exact prior operating files permits the same unchanged pending job to continue. Released runs remain inspectable after upgrades, with their saved operating version and artifact-integrity checks retained. Loaded extension/package comparison adds a dispatch guard; file hashes alone do not attest host execution or migrate approvals.

Keep bound operating files stable while a case continues. An owner-approved correction may instead supersede unsafe unreleased cases with a new operating version and fresh intakes. This is the selected path for the held September and October drafts and replaces the earlier instruction to wait until release before adopting changes. Preserve both originals, their outputs and clean passes; never rewind or migrate their state, reuse their passes, or invent an owner-revision command. Documentation outside the operating identity may record observations without changing a case. Completion of an original is not completion of its replacement, even when source bytes are unchanged.

Before resuming, read `status` and reconcile the durable state with saved dispatches and returned files. Reuse accepted work only when identities still match. Exact accepted receipt repeats are idempotent; conflicting, stale, wrong-role and mismatched returns are rejected. Missing output is pending work, not success. If state cannot be reconciled, stop with an explicit non-release reason rather than reconstructing approval from narrative memory.

A retry must not consume the same accepted return twice or create another release. Recovery regressions cover an interrupted atomic state replacement, pending-job preservation, rejection while paused, and exact acceptance after recovery without duplicate state mutation. Actual corrected-case evidence preserves an interrupted writer response and a framed critic response, repaired by their original contexts before acceptance. Resume continues a known case; revised source, changed request, new period or operating identity requires fresh intake and review. These are bounded observations, not a guarantee against every crash point.

## Updates and reproducibility

Treat a new observation period or changed input as a separately identifiable research case. Preserve the prior delivered manifest, identify what changed, recalculate affected evidence, and obtain fresh candidate reviews. Never overwrite historical delivery evidence to make it appear to reflect later information.

A reproducible delivery identifies the request, source bytes, observation coverage, units, mapping and benchmark assumptions, declared scenarios, calculation version, evidence packet, final report, both critic returns, release authorization and manifest. Material claims must point to inspectable evidence, not merely a filename. Document missing publication timing and revisions separately from the observation cutoff.

An export includes the normalized `source.csv`, `request.json`, `reproduction.json`, and complete saved agent trace alongside the released brief, evidence, reviews and manifest. `evidence.source.file` is `source.csv` so the evidence refers to its standalone normalized input. Reproduce deterministic metrics using the exported request/source and matching operating version. Model output need not be identical across fresh generations: provenance and review identify which output was actually accepted. Keep checks for historical replay, prepared synthetic responses and actual host execution distinct.

Verify an existing released export from the repository root, replacing `YYYY-MM-DD` with its directory:

```powershell
python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD
```

The standard-library verifier recomputes the full evidence object from the exported request and source, checks manifest file digests, and reconciles the released state, candidate, exactly four clean reviews, accepted receipts and saved job bindings. A failure exits nonzero; retain the error and resolve the mismatch before treating the export as verified. Its receipt checks establish internal consistency. Independently confirming genuine host execution requires comparison with the actual host transcript.

All 38 integrated tests passed from the earlier verified full-history extraction. Both actual complete private exports reproduced 144 metrics, six accepted returns and four clean reviews each; their private source/trace were external inputs to that extracted-code check. The [public selected reports](evidence/released/README.md) and experiment bundle are readable offline but are not complete export directories. The standalone verifier is now included in `operating_version`, reads copies and does not advance or release a case. An unreleased live run is not a released export suitable for this command.

The private runtime root is `.tiltwise\runs\` and is not tracked. Use `export RUN DEST` to materialize delivery artifacts, then inspect them before public staging or handover; export alone does not authorize publication. Deliberately selected factual numeric research extracts and derived briefs may be published with owner approval, provenance, visible declared assumptions and exact scope. This does not establish provider redistribution rights. Raw provider archives, unrelated private source, customer data, full private operating state, credentials and personal notes stay excluded. Packaging preserves complete development history while excluding host checkpoints, local logs and configuration; the [archive record](verification.md#verified-company-archive-24-december) gives actual extraction and bounded object-screen results.

## Improving the service

Record an observed weakness from a real check or delivered case. Freeze evaluation criteria, compare baseline and candidate on separate development and reserved cases, obtain independent review, and record the owner's adoption or retention decision. Version an adopted change and retain a rollback route. A cleaner-looking report alone does not establish improved correctness or usefulness; unsuccessful changes and unchanged baselines are valid outcomes.

The completed [focus-range-v1 experiment](evidence/focus-range-v1/README.md) preregistered four genuine fresh peer outputs on held-out February 2024 declared-percent and November 2022 source-unit cases. Baseline/proposed focus counts were 25/29 and 9/15; all passed, so no reliability or performance gain was demonstrated. The independent evaluator recommended exact analyst-only schema alignment with the existing 1–30-entry gate. The owner adopted that one-line change during held-run supersession. Isolated byte-exact rollback passed, eight live inputs remained unchanged and all 55 artifact hashes were recomputed. This experiment did not test the separate writer correction; its fresh delivery and owner acceptance are recorded separately.
