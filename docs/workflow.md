# Research workflow and role contracts

This is Tiltwise's operating contract. The established calculator has historical evidence; the new controller and host-backed workflow require the checks in the [verification register](verification.md). A diagram or source file does not establish that a model or release actually ran.

## Annotated workflow

```mermaid
flowchart TD
    O[Owner: scope, source permission, research-only mandate] --> I[Intake: validate request and persist run]
    I --> C[Python analytics: validate inputs, calculate, bind evidence]
    C --> G{Evidence and unit gates}
    G -->|Invalid data or unsupported metric| B[Blocked: explicit reason, no release]
    G -->|Eligible evidence| A[Analyst: interpret deterministic evidence]
    A --> W[Writer: claims cite evidence; limitations visible]
    W --> F[Freeze candidate and evidence identities]
    F --> E[Evidence critic: fresh read-only context]
    F --> M[Mandate critic: separate fresh read-only context]
    E --> R{Controller: both independent returns valid?}
    M --> R
    R -->|Findings; revision budget remains| V[Record findings; invalidate prior candidate reviews]
    V --> W
    R -->|Budget exhausted or identity mismatch| B
    R -->|Both accept the same frozen candidate| Y[Ready: awaiting owner release]
    Y --> H{Owner authorizes exact research delivery}
    H -->|Authorized| D[Release: report, evidence, reviews, manifest]
    H -->|Withheld| Y
    I -. Persist every accepted transition .-> S[(Durable run state)]
    R -. Persist accepted returns and remaining budget .-> S
    S --> N[Resume: reconcile identities and accepted work]
    N -. Continue only the eligible stage .-> C
    D --> U[New period or revised source: separate intake]
    U --> I
    D --> Q[Evaluate observed weakness; separate adoption decision]
```

Solid arrows show dependencies. The critics may execute independently because both receive the same frozen candidate. Dashed arrows describe persistence and recovery, not permission to rerun completed work. Resume reconciles the saved stage and continues there; it must not blindly restart analytics or delivery. A candidate or evidence change invalidates earlier review. An exhausted budget ends without release.

## Role contracts

Skill descriptions below identify responsibilities; five reusable `SKILL.md` resources are being integrated with the native host workflow. The delivered package must expose their actual registered names, supporting resources, and supported tools. All roles use only approved sources. A role request must state the run/task identity, allowed actions, evidence identity, expected output, and applicable budget.

| Role | Inputs | Outputs | Tools | Skills | Sources and knowledge | Permissions and limits |
| --- | --- | --- | --- | --- | --- | --- |
| Owner | Research need, source permissions, candidate, reviews and limitations | Scope, budgets, exact-artifact release decision, separate change-adoption decision | Human review; controller release interface | Research framing and acceptance | Customer mandate, approved definitions, final evidence | Authorizes research delivery only; no trading authority delegated |
| Orchestrator | Request, persisted status, eligible next task, specialist returns | Scoped dispatches and reconciled progress | Host delegation; CLI intake/status/next/accept/resume | Coordination and recovery | Current workflow, role instructions, run manifest | State changes through controller; cannot waive gates or author critic acceptance |
| Deterministic engine/controller | Validated raw input, units, portfolio/benchmark/scenario definitions, typed role returns | Numerical packet, identities, task eligibility, budgets, state and release manifest | Standard-library Python and local approved files | Validation, calculation and durable transitions | Source schema, metric definitions, current implementation version | No model judgment; reject unsupported operations; never place trades |
| Evidence analyst | Approved request, computed packet, source manifest and limits | Findings linked to exact evidence, missingness and interpretation limits | Read packet/source; approved deterministic checks | Evidence preparation and financial interpretation | Six-style definitions, observation periods, verified units | Cannot replace calculations with estimates, change raw inputs or approve own work |
| Brief writer | Accepted analysis, frozen evidence, customer question and report contract | Candidate research brief with traceable material claims | Read approved evidence; return candidate content | Evidence-linked composition | Analyst findings, manifest, permitted report structure | No fabricated numbers, causal narratives or external facts; no release permission |
| Evidence critic | Frozen candidate and evidence, material-claim list and numeric rubric | Structured findings and acceptance/rejection for exact identities | Read-only inspection; deterministic recomputation | Independent evidence review | Raw rows, formulas, units, periods and source limitations | Separate context from builders; cannot edit candidate, change gates or release |
| Mandate critic | Same frozen candidate, owner mandate, limitations and prior findings | Structured usefulness, unsupported-claim and scope findings | Read-only inspection of approved artifacts | Independent product and mandate review | Company contract, research-only authority, disclosure rules | Separate context from writer and evidence critic; cannot edit or approve another version |
| Improvement evaluator, when needed | Observed weakness, fixed criteria, baseline/candidate outputs and versions | Independent comparison, adopt/retain recommendation and rollback evidence | Focused checks and read-only evaluation | Controlled comparison and regression review | Reserved cases, current acceptance policy | Cannot silently change live rules or adopt its own work; owner decides adoption |

The evaluator is an occasional evaluation responsibility, not an extra mandatory agent on every customer run. Skills guide behavior. Tools carry out approved operations. Python supplies arithmetic and hard gates. The owner supplies consequential authorization.

## Commands and handoffs

The CLI contract is `python .\src\tiltwise.py` with `intake REQUEST.json`, `status RUN`, `next RUN`, `accept RUN RECEIPT.json`, `resume RUN`, `release RUN --owner NAME`, `export RUN DEST`, and `package --output ZIP`. Invocation tests remain pending until recorded.

| Request field | Contract |
| --- | --- |
| `source` | Approved CSV path resolved relative to the request JSON file |
| `month` | Requested observation month in `YYYY-MM` form |
| `units` | `percent`, `decimal`, or `source`; `source` preserves unknown units and inhibits compounding |
| `source_label`, `source_url`, `retrieved_at` | Declared provenance; retrieval time does not by itself establish historical availability |
| `portfolio`, `benchmark` | Explicit six-sleeve decimal-string weight mappings, each summing to one; no silent normalization |
| `horizons` | Requested monthly horizons, such as `[1, 3, 12]`; each requires adequate eligible history |
| `scenarios` | Named assumptions, each with `name` and `shocks`; results remain conditional |
| `customer`, `title` | Intended research audience and report title; public examples must not disclose private identities |

Required/optional field details and exact sleeve/shock keys are governed by the delivered validator and examples. Unsupported fields, units, missing data, and invalid weights must fail clearly rather than be guessed.

The current operating example is `examples/mandate.json`. It points to the private normalized Kenneth R. French source, declares percent units and October 2026 as the review month, requests 1-, 3-, and 12-month horizons, and supplies approved house allocation/benchmark weights and named shocks. Those weights and scenarios are assumptions, not client holdings or observed scenario outcomes. Acquisition uses `python .\src\acquire.py .\.tiltwise\sources\current` once for a new destination; later snapshots need a new private directory and an updated request. Provider missing tokens `-99.99` and `-999` are invalid inputs, not extreme returns.

1. **Intake:** validate the request and approved inputs, persist their identities, calculate eligible evidence, and return a run reference. Reject unsupported units or missing data for metrics that require them.
2. **Dispatch:** ask for the next eligible task. Send its frozen instructions and allowed artifacts to a real isolated host context. Persist dispatch identity; a prepared response file is not proof of delegation.
3. **Accept:** submit the structured return. Validate role/task/run identities, source/evidence binding, candidate binding where applicable, schema and permitted claims before advancing state. A rejected return must not silently mutate accepted work.
4. **Review:** freeze the writer's candidate. Dispatch both critics independently against it. Findings produce a new candidate only within the persisted revision budget; all required reviews must then apply to the new candidate.
5. **Release:** when ready, record owner authorization for the exact accepted candidate and create its delivery manifest. A supplied owner name is an approval record, not authentication by itself. No command is authorized to execute trades.

Receipt schemas and the service's public-safe sample paths must ship with the implementation. Do not invent successful receipts to satisfy a gate. The host integration must demonstrate actual registration, tools, role instructions, skills and dispatch behavior on the installed host version. Use the reusable skills for their stated responsibilities and retain task-scoped evidence of their use; merely including five files is not execution evidence.

## Durable operation and recovery

The controller is the authority for state transitions. It must persist run identity, implementation/schema version, input and evidence identities, candidate identity, accepted/pending tasks, remaining revision budget, review findings, and release state. Atomic persistence and concurrent-writer behavior require validation, not a documentation claim.

Before resuming, read `status` and reconcile the durable state with saved dispatches and returned files. Reuse accepted work only when identities still match. Reject or quarantine stale, duplicate, wrong-role and mismatched returns. Missing output is pending work, not success. If state cannot be reconciled, stop with an explicit non-release reason rather than reconstructing approval from narrative memory.

A retry must not consume the same accepted return twice or create another release. Recovery tests must cover interruption before return acceptance and after accepted work is persisted. Resume is continuation of a known case; a revised source, changed request, new period, changed metric definition or implementation change that affects evidence needs explicit invalidation and fresh eligible review.

## Updates and reproducibility

Treat a new observation period or changed input as a separately identifiable research case. Preserve the prior delivered manifest, identify what changed, recalculate affected evidence, and obtain fresh candidate reviews. Never overwrite historical delivery evidence to make it appear to reflect later information.

A reproducible delivery identifies the request, source bytes, observation coverage, units, mapping and benchmark assumptions, declared scenarios, calculation version, evidence packet, final report, both critic returns, release authorization and manifest. Material claims must point to inspectable evidence, not merely a filename. Document missing publication timing and revisions separately from the observation cutoff.

The exact offline check should reproduce deterministic numbers from the included authorized input. Model output need not be identical across fresh generations: provenance and review must identify which output was actually accepted. Keep checks for historical replay, prepared synthetic responses and actual host execution distinct.

The private runtime root is `.tiltwise\runs\` and is not tracked. Use `export RUN DEST` to explicitly materialize delivery artifacts, then inspect them before public staging or handover. Any public `runs/` examples contain only synthetic or approved redistributable information. Customer holdings, raw customer files, private state, prompts containing customer information, credentials and personal notes are excluded from public staging and packages. Configuring a private path does not by itself prove exclusion; inspect staged files and extracted archives. Optional identity metadata is for a private package only and must not be published in the company README.

## Improving the service

Record an observed weakness from a real check or delivered case. Freeze evaluation criteria, compare baseline and candidate on separate development and reserved cases, obtain independent review, and record the owner's adoption or retention decision. Version an adopted change and retain a rollback route. A cleaner-looking report alone does not establish improved correctness or usefulness; unsuccessful changes and unchanged baselines are valid outcomes.
