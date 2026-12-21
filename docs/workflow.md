# Research workflow and role contracts

This is Tiltwise's operating contract. The original September and October cases completed genuine writers and four clean reviews each, but the owner withheld release over false metric-blocking claims. A corrected operating version and fresh intakes are authorized; correction execution remains pending in the [verification register](verification.md). Ready state and clean reviews do not establish report usefulness or authorize release.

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

Required/optional field details and exact sleeve/shock keys are governed by the delivered validator and examples. Unsupported fields, units, missing data, and invalid weights must fail clearly rather than be guessed.

Normalized source bytes do not independently verify a unit declaration. Read `units`, `metrics` and `unavailable` together: a caveat about that declaration does not make an already computed metric unavailable. Writers must address requested horizon, risk and scenario findings when present and explain recorded reasons when absent. Both critics must challenge false blocking claims and omitted requested coverage while retaining assumption, history and conditional-scenario limitations.

The current operating example is `examples/mandate.json`. It points to the private normalized Kenneth R. French source, declares percent units and October 2026 as the review month, requests 1-, 3-, and 12-month horizons, and supplies approved house allocation/benchmark weights and named shocks. Those weights and scenarios are assumptions, not client holdings or observed scenario outcomes. Acquisition uses `python .\src\acquire.py .\.tiltwise\sources\current` once for a new destination; later snapshots need a new private directory and an updated request. Provider missing tokens `-99.99` and `-999` are invalid inputs, not extreme returns.

1. **Intake:** validate the request and approved inputs, persist their identities, calculate eligible evidence, and return a run reference. Reject unsupported units or missing data for metrics that require them.
2. **Dispatch:** ask for the next eligible task. Send its frozen instructions and allowed artifacts to a fresh separate host context. Persist dispatch identity; a prepared response file is not proof of delegation. Peer context separation does not enforce a tool sandbox.
3. **Accept:** submit the structured return. Validate role/task/run identities, source/evidence binding, candidate binding where applicable, schema and permitted claims before advancing state. A rejected return must not silently mutate accepted work.
4. **Review:** freeze the writer's candidate. Dispatch both critics independently against it. Findings produce a new candidate only within the persisted revision budget; all required reviews must then apply to the new candidate.
5. **Release:** when ready and substantively accepted by the owner, record authorization for the exact candidate and create its delivery manifest. The owner can withhold release despite clean critic returns. A supplied owner name is an approval record, not authentication by itself. No command is authorized to execute trades.

Each saved job contains its exact prompt, output schema and binding identities. Do not invent successful receipts to satisfy a gate. Use the reusable skills for their stated responsibilities and retain task-scoped evidence of their use; merely including five files is not execution evidence.

## Manual host I/O recipe

The operating fallback uses host `create_session` peer contexts on the current supported provider without a model override, preserving the controller's exact saved jobs. Genuine analyst/writer/review execution brought both original cases to ready; the owner then withheld release over their semantic failure. Fresh correction execution is pending in the [verification register](verification.md). Traces show saved full-job reads, with tools available and instruction restrictions rather than a sandbox. Native launch is unavailable; both earlier explore attempts failed at zero turns with HTTP 400, `The requested model is not supported.`, producing no output. The orchestrator executes controller commands and writes receipts.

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

3. **Build the receipt.** Save only the actual returned structured output, without editing its judgments or values, as `agent-output-JOB_ID.json` inside the private run directory. Set `$hostRunReference`, `$agentId`, and `$actualToolNames` from the observed coordinating reference, peer context ID and tool availability. `workflow_run_id` carries the coordinating reference for this route; it must not be described as a native SDK workflow ID. Assemble the controller envelope from the saved job:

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

Both originals subsequently completed genuine writers and four clean reviews: September `8369e8b330f27f2c16f61e60` reached ready revision 13; October `fc95099f00b96b1dab79aeff` reached ready revision 15. Exact candidates are recorded in the verification register. Both writers falsely blocked computed horizons, risk and scenarios despite `units=percent` and `unavailable=[]`; the owner withheld release. Preserve the outputs and passes. The selected correction is a new operating version and fresh intakes from the same original requests/source, without state rewind, migration, pass reuse or an invented owner-revision command. One worker is executing the fresh roles and will stop before release; no corrected completion is asserted.

5. **Release separately.** Once ready and authorized, use `release RUN --owner NAME`, then `export RUN DEST` to a new destination. The manual host agent has no release authority. Export and packaging are distinct operations with their own verification checks.

## Native host adapter and current limitation

The submitted adapter defines workflow `tiltwise-deliver` and tools `tiltwise_run({run_dir, pause_after_evidence?})`, `tiltwise_resume({workflow_run_id})`, and `tiltwise_status({run_dir, workflow_run_id?})`. Its workflow-owned roles use `infer: false` and `tools: []`; it invokes the saved role prompt and output schema, and sends actual results through the same controller `accept` gate. It provides no release or export tool. A host checkpoint after the analyst is distinct from controller `pause`.

Syntax checks and a bounded import/bootstrap probe succeeded. The current VS Code host launch provider rejects the session extension path before a Node process starts, preventing native workflow/model execution; standalone import does not prove it. Lightweight explore also failed before any model turn. The genuine peer workflows above use a different route with tools available and instruction limits. They do not verify the native adapter's declared `tools: []`, native journaling or native memoization, and they do not waive controller gates.

## Durable operation and recovery

The controller is the authority for state transitions. It must persist run identity, implementation/schema version, input and evidence identities, candidate identity, accepted/pending tasks, remaining revision budget, review findings, and release state. Atomic persistence and concurrent-writer behavior require validation, not a documentation claim.

Intake binds `operating_version` to content hashes of the analytics, controller, `company.json`, native adapter, and all five skills. An active run rejects an operating-version change with an explicit new-intake error; start a new case instead of altering state or reusing its reviews. Released runs remain inspectable after upgrades, with their saved operating version and artifact-integrity checks retained.

Keep bound operating files stable while a case continues. An owner-approved correction may instead supersede unsafe unreleased cases with a new operating version and fresh intakes. This is the selected path for the held September and October drafts and replaces the earlier instruction to wait until release before adopting changes. Preserve both originals, their outputs and clean passes; never rewind or migrate their state, reuse their passes, or invent an owner-revision command. Documentation outside the operating identity may record observations without changing a case. Completion of an original is not completion of its replacement, even when source bytes are unchanged.

Before resuming, read `status` and reconcile the durable state with saved dispatches and returned files. Reuse accepted work only when identities still match. Exact accepted receipt repeats are idempotent; conflicting, stale, wrong-role and mismatched returns are rejected. Missing output is pending work, not success. If state cannot be reconciled, stop with an explicit non-release reason rather than reconstructing approval from narrative memory.

A retry must not consume the same accepted return twice or create another release. Recovery tests must cover interruption before return acceptance and after accepted work is persisted. Resume is continuation of a known case; a revised source, changed request, new period, changed metric definition or implementation change that affects evidence needs explicit invalidation and fresh eligible review.

## Updates and reproducibility

Treat a new observation period or changed input as a separately identifiable research case. Preserve the prior delivered manifest, identify what changed, recalculate affected evidence, and obtain fresh candidate reviews. Never overwrite historical delivery evidence to make it appear to reflect later information.

A reproducible delivery identifies the request, source bytes, observation coverage, units, mapping and benchmark assumptions, declared scenarios, calculation version, evidence packet, final report, both critic returns, release authorization and manifest. Material claims must point to inspectable evidence, not merely a filename. Document missing publication timing and revisions separately from the observation cutoff.

An export includes the normalized `source.csv`, `request.json`, `reproduction.json`, and complete saved agent trace alongside the released brief, evidence, reviews and manifest. `evidence.source.file` is `source.csv` so the evidence refers to its standalone normalized input. Reproduce deterministic metrics using the exported request/source and matching operating version. Model output need not be identical across fresh generations: provenance and review identify which output was actually accepted. Keep checks for historical replay, prepared synthetic responses and actual host execution distinct.

Verify an existing released export from the repository root, replacing `YYYY-MM-DD` with its directory:

```powershell
python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD
```

The standard-library verifier recomputes the full evidence object from the exported request and source, checks manifest file digests, and reconciles the released state, candidate, exactly four clean reviews, accepted receipts and saved job bindings. A failure exits nonzero; retain the error and resolve the mismatch before treating the export as verified. Its receipt checks establish internal consistency. Independently confirming genuine host execution requires comparison with the actual host transcript.

The coordinator reports 30 integrated tests passing in 8.667 seconds, four real invalid-input rejections, and independent checks of 32 exact rational metrics for each original month plus drawdown/sample-standard-deviation risk agreement within `1e-13` and frozen-run reproduction. These are separate from model output quality. The preliminary archive passed 29 tests offline in 5.916 seconds against an earlier version and does not validate this correction. Fresh corrected completion, release/export, browser inspection and final archive verification remain pending in the [verification register](verification.md). The standalone verifier is outside `operating_version` and reads exported copies; it does not advance or release an active case. An unreleased live run is not a released export suitable for this command.

The private runtime root is `.tiltwise\runs\` and is not tracked. Use `export RUN DEST` to materialize delivery artifacts, then inspect them before public staging or handover; export alone does not authorize publication. Deliberately selected factual numeric research extracts and derived briefs may be published with owner approval, provenance, visible declared assumptions and exact scope. Label synthetic examples, prepared replays and actual host executions accurately. This does not establish a provider redistribution licence. Raw provider archives, unrelated private source, customer holdings, raw customer files, full private operating state, private prompts, credentials and personal notes stay excluded. A preliminary filename-only scan checked 165 reachable-history object paths and 221 archive paths without finding excluded private filenames; sanitized Git configuration had no remote URL. These checks do not attest arbitrary secret absence or replace final archive inspection.

## Improving the service

Record an observed weakness from a real check or delivered case. Freeze evaluation criteria, compare baseline and candidate on separate development and reserved cases, obtain independent review, and record the owner's adoption or retention decision. Version an adopted change and retain a rollback route. A cleaner-looking report alone does not establish improved correctness or usefulness; unsuccessful changes and unchanged baselines are valid outcomes.

The completed `focus-range-v1` experiment preregistered four genuine fresh peer outputs on held-out February 2024 declared-percent and November 2022 source-unit cases. Baseline/proposed focus counts were 25/29 and 9/15 respectively; all passed, so neither baseline failed and no reliability or performance gain was demonstrated. The independent evaluator recommended exact analyst-only schema alignment with the existing 1–30-entry acceptance gate, with no criterion regression. The owner adopted that one-line schema change during held-run supersession. Isolated byte-exact rollback passed, eight live inputs remained unchanged, and the coordinator independently recomputed all 55 artifact hashes successfully. Raw experiment records remain private. This schema alignment does not fix the semantic writer failure; mode-specific unit limitations and writer/critic reconciliation are separate corrections whose fresh delivery execution remains pending.
