# Lecture application audit

## Finding and scope

**StyleScope does not appear on any page of Lectures 1-3.** The complete PDF page ranges checked are Lecture 1 pages 1-40, Lecture 2 pages 1-57, and Lecture 3 pages 1-57. The StyleScope name and proposed research service were introduced in this project discussion, not taken from a lecture slide.

The narrower overlap is in the separate [supplied notebook](../../intro_to_pandas.ipynb): cell 43 loads the six-portfolio CSV; cell 64, exercises 6-7, asks for `SMALL HiBM - SMALL LoBM` and the name `small HML`. This is a notebook cell, not a lecture PDF page. The [earlier exercise README](../../style-scope/README.md) acknowledges that calculation's origin. These local provenance sources are outside this repository and are not copied into its published contents.

The earlier conclusion that this overlap required abandoning StyleScope was too strong. The owner clarified that a standard notebook calculation may be reused if the StyleScope product itself is not a lecture example, and selected StyleScope with a more ambitious scope. Its proposed distinction is recurring style research and portfolio diagnostics with verifiable evidence, genuine agent review, updates, recovery, and evaluated improvement. Standard formulas are not claimed as novel, and no market-first innovation claim is supported. The current two-month calculator remains only an implemented foundation.

This audit covers **all 154 PDF pages**: Lecture 1 has 40, Lecture 2 has 57, and Lecture 3 has 57. Page numbers are PDF page positions, not printed slide numbers. Concepts below are paraphrases. The separate final brief governs submission; the QT specification is a reference design, not an extra set of mandatory features.

## Reading the evidence

Every row states a considered application or disposition. A useful course page need not produce a feature: an introductory page establishes context, an alternative architecture can be rejected, and a host-specific setup can be translated to the chosen host.

| Status | Meaning |
| --- | --- |
| Applied | A concrete, inspectable practice or artifact exists. This does not certify the full final product. |
| Partial | A foundation exists, but the page's complete outcome has not been demonstrated. |
| Planned | A specific application or acceptance check is identified; it has not run. |
| Considered | Deliberately not selected, optional, or deferred for the stated reason. |
| Background | Orientation, assessment, context, or a human learning activity rather than product functionality. |

Evidence identifiers keep the page tables readable:

| Identifier | Inspectable evidence |
| --- | --- |
| RULES | [Engineering instructions](../AGENTS.md): no code comments/docstrings, preserved inputs/history, honest evidence, independent product scope |
| BRIEF | [Task brief](plans/task.md): the selected direction, current calculator contract, and proposed broader analytics and agent/controller design |
| CORE | [Financial prototype](../src/style_snapshot.py): validated CSV input, exact calculation, source identity, explicit errors |
| TEST | [Focused tests](../tests/test_style_snapshot.py) and [synthetic fixture](../tests/fixtures/portfolios.csv) |
| PACKET | [Saved synthetic packet](../examples/synthetic-2020-02.json): actual CLI output, not model execution |
| RECORD | [Verification record](verification.md): executed checks and outstanding work, including the fresh local checkout |
| GIT | [Git workflow](git-workflow.md), the actual local commits, and the dedicated publication branch |
| SCOPE | [Project status](../README.md) and the originality finding above |

An artifact's existence is not proof that an agent executed it. All current runtime evidence concerns the calculator. There is no implemented GPT team, report delivery, controller, recovery demonstration, recurring update demonstration, or evaluated Evo round.

## Lecture 1: 40 pages

| Page | Concept | Application, evidence, or concrete gap | Status |
| --- | --- | --- | --- |
| L1-01 | Course introduction | Establishes the course context; does not require a product screen or feature. | Background |
| L1-02 | Instructor and contact information | Retain as a route for course clarifications; personal contact details do not belong in the product. | Background |
| L1-03 | Assessment and an own-work/study project | The final project is 60% and participation 40%. StyleScope is selected under the clarified scope; the full research service and required workflow evidence remain to be built. | Partial |
| L1-04 | AI use and responsibility | RECORD separates observed results from plans; the owner remains responsible for the submission and financial interpretation. A final disclosure must describe actual AI use. | Partial |
| L1-05 | Engineering roadmap | BRIEF sequences definition, calculation, reusable work, team, recovery, and improvement. Its broader StyleScope analytics are proposed, not executed. | Applied |
| L1-06 | Coding agents, Git, Python, and output tools | Python and Git are used and GPT/VS Code is selected. Actual specialist integration and customer output remain missing. | Partial |
| L1-07 | Audience experience poll | A classroom calibration activity; it does not justify collecting user-survey data in the prototype. | Background |
| L1-08 | Roadmap/navigation | Use the course order to orient the build; no separate implementation follows from a navigation page. | Background |
| L1-09 | Sourced agent output versus memory-based error | CORE binds numbers to source rows and bytes. Future model claims must cite verified evidence; this has not been tested on a model-written report. | Partial |
| L1-10 | Conversation versus durable agent artifacts | CORE, TEST, PACKET, and RECORD are saved artifacts. A durable customer report and actual agent returns are still needed. | Partial |
| L1-11 | Choosing suitable agent tasks | Delegate evidence interpretation and independent critique, while code performs arithmetic. StyleScope's research and review needs must justify the actual role boundaries. | Planned |
| L1-12 | Finance value chain and human judgment | BRIEF reserves source selection, definitions, release, and investment decisions for the owner. Operational enforcement has not been demonstrated. | Partial |
| L1-13 | Rerunnable source-to-script-to-output-to-commit chain | CORE through PACKET and meaningful commits is reproducible; RECORD includes a fresh-checkout check. The chain has not reached a reviewed customer memo. | Partial |
| L1-14 | Roadmap/navigation | Maintains course sequence; no additional product feature is required. | Background |
| L1-15 | Model, harness, tools, and permissions | BRIEF distinguishes GPT judgment from Python calculations and gates. The selected host's actual tool permissions and handoffs still need verification. | Partial |
| L1-16 | Context visibility and instruction files | RULES contains shareable conventions. Detailed session memory is outside the repository; ignored or local does not mean invisible to an agent. | Applied |
| L1-17 | Model uncertainty and source verification | CORE emits limitations and RECORD preserves unknown units/publication timing. Future prose must reject unsupported causal or predictive claims. | Partial |
| L1-18 | Permission modes | Specify read/write/release boundaries per role and verify them in GPT's host. Do not transplant Kimi permission labels as if they enforce anything here. | Planned |
| L1-19 | Permission exercise | Turn the lesson into negative permission checks, such as a Critic unable to alter a candidate or release it. No such role-level test has run. | Planned |
| L1-20 | Roadmap/navigation | Transition to tooling setup; no runtime feature follows. | Background |
| L1-21 | Kimi installation | GPT in VS Code is the owner's chosen substitute. Installing a second host adds no necessary outcome; equivalent role/tool behavior must be verified later. | Considered |
| L1-22 | First login/session/status/run | Existing GPT work and real Python commands establish a working bench. They do not prove a reusable multi-agent project run. | Partial |
| L1-23 | Agent hosts, instructions, continuity, and skills | Use the chosen host's native capabilities with submitted source and traceable skill loading. Kimi-specific paths are not portability requirements. | Planned |
| L1-24 | Roadmap/navigation | Introduces Git setup; no independent feature. | Background |
| L1-25 | Git installation and author identity | Git is available and an existing author identity is configured. Preserve it rather than modifying machine-wide settings unnecessarily. | Applied |
| L1-26 | SSH authentication and key privacy | Existing SSH authenticated as Siyezzz. GIT uses that route; no private key or token is requested, copied, or committed. | Applied |
| L1-27 | Clone, pull, stage, commit, push | GIT defines fetch/fast-forward, explicit staging, focused checks, meaningful commits, normal push, and remote-head verification. Existing remote main is preserved. | Applied |
| L1-28 | Working tree, index, history, and remote | Separate staging from committing and pushing. The dedicated branch preserves the local prototype and unrelated upstream scaffold without force-pushing or rewriting either. | Applied |
| L1-29 | Roadmap/navigation | Introduces document tooling; not a deliverable itself. | Background |
| L1-30 | LaTeX installation | PDF is not mandatory in the final brief. Defer this installation unless a selected deliverable needs it. | Considered |
| L1-31 | Roadmap/navigation | Tooling transition only. | Background |
| L1-32 | VS Code and extensions | VS Code is the active workbench. Existing Python execution is verified; no new extension is necessary merely to satisfy this page. | Applied |
| L1-33 | First LaTeX build | Apply compile-and-inspect if PDF is selected. Do not create an irrelevant hello-world PDF for lecture coverage. | Considered |
| L1-34 | Roadmap/navigation | Transition from setup to evidence work; no runtime feature. | Background |
| L1-35 | Peer-company lab and checked publication | Keep inspect/check-before-push in GIT. Reject the Apple/Microsoft peer-report topic as the final product; its company set and page limit are lab-specific. | Applied |
| L1-36 | Precise source, period, unit, and missing-data contract | BRIEF and CORE define required columns, months, missingness, and errors; unknown source units remain explicit. Broader analytics need additional explicit input contracts. | Applied |
| L1-37 | Filing taxonomy drift and appropriate source selection | Reuse schema/source-version checks if a new product reads filings. Do not add an XBRL subsystem without that need or claim this CSV validates filing selection. | Considered |
| L1-38 | Comparable financial periods | CORE requires the immediately preceding calendar month. TEST covers January and missing-month cases. A new product must define its own comparable periods. | Applied |
| L1-39 | Unit-scaling mistakes | CORE preserves source units and avoids invented percentages; TEST checks exact arithmetic. Real-source unit verification remains unresolved, so the complete outcome is not proved. | Partial |
| L1-40 | Evidence-based memo and limitations | PACKET carries limitations. A concise, evidence-linked customer memo still needs actual drafting, independent critique, and inspection. | Partial |

## Lecture 2: 57 pages

| Page | Concept | Application, evidence, or concrete gap | Status |
| --- | --- | --- | --- |
| L2-01 | Lecture introduction | Frames reusable short workflows; no product feature. | Background |
| L2-02 | Prompt, context, harness, loop, and graph | BRIEF separates task instructions and role context from code-owned execution rules; a runnable graph is still absent. | Partial |
| L2-03 | Contents/navigation | Guides coverage; no independent artifact is necessary. | Background |
| L2-04 | Prompt, inspect, check, revise | RECORD documents executed tests and a real line-ending/digest correction. Model-report inspection and repair remain unproved. | Partial |
| L2-05 | Instruction, context, input, output anatomy | BRIEF explicitly defines the question, allowed input, JSON output, limitations, and acceptance. Future prompts must preserve that structure for the new problem. | Applied |
| L2-06 | Scope and explicit missingness | CORE rejects missing immediate months and invalid selected values rather than silently substituting zero or another period. TEST exercises those failures. | Applied |
| L2-07 | Roles do not create factual knowledge | BRIEF gives specialists evidence and limits; named roles alone are not execution or expertise. Actual grounded specialist returns remain missing. | Partial |
| L2-08 | Output format | CORE emits deterministic versioned JSON with decimal strings; PACKET and TEST establish the actual shape. | Applied |
| L2-09 | A better structured prompt | BRIEF is a task/output contract. Reusable, tested GPT request templates for StyleScope are still required. | Partial |
| L2-10 | Roadmap/navigation | Moves to examples; no runtime feature. | Background |
| L2-11 | One-shot and few-shot examples | Add only examples that clarify a real ambiguity in the chosen role. The current synthetic packet tests code and is not evidence of few-shot model performance. | Planned |
| L2-12 | Typical and boundary examples | TEST covers a normal packet, negative-but-improving spreads, year rollover, missing inputs, and precision beyond the default Decimal context. | Applied |
| L2-13 | Structured labels and evidence references | CORE supplies structured evidence and limitations. Model claim labels and structured Critic findings remain proposed; do not reuse the lesson's financial example as the product. | Partial |
| L2-14 | Syntax, schema, evidence, and meaning checks | TEST validates parsing/output behavior and RECORD includes independent arithmetic. Report-schema and claim-to-evidence semantic gates do not exist yet. | Partial |
| L2-15 | Prompting exercise | Transfer explicit acceptance and adversarial cases to StyleScope; do not present the classroom example itself as the new service. | Considered |
| L2-16 | Roadmap/navigation | Moves to calculations and assumptions; no implementation on its own. | Background |
| L2-17 | Explain reasoning and calculation | CORE exposes inputs, periods, formulas, and outputs. Future prose should provide concise checkable reasons, without claiming access to a model's private reasoning. | Partial |
| L2-18 | Assumptions and clarification | SCOPE records unknown units and the owner's clarification selecting StyleScope. Broader customer/input assumptions still need explicit definitions before implementation. | Partial |
| L2-19 | Python performs arithmetic | CORE uses deterministic Decimal calculations; no language-model estimate or binary-float intermediate supplies its financial numbers. | Applied |
| L2-20 | Reproducible wrong formulas and independent checks | TEST uses hand-constructed expected results; RECORD records a separate CSV/Decimal replay without the calculator's helpers. Do not adopt the lesson's return example as a new product. | Applied |
| L2-21 | Roadmap/navigation | Introduces repair; no feature is needed. | Background |
| L2-22 | Repair the general rule and rerun regressions | RECORD describes fixing checkout line endings at the source/attributes level, regenerating the packet, and passing a fresh checkout rather than editing a failing expected value alone. | Applied |
| L2-23 | Prompting checklist | BRIEF covers scope, evidence, output, and failure criteria. Actual GPT request/return evaluation against the checklist is outstanding. | Partial |
| L2-24 | Roadmap/navigation | Introduces context and skills; no runtime feature. | Background |
| L2-25 | Minimal working context | RULES remains concise and detailed private memory stays outside Git. Per-role context bundles and their size/usefulness are not verified. | Partial |
| L2-26 | Reusable skills | Implement evidence preparation, composition, and review procedures against explicit StyleScope contracts. No project skill has been executed. | Planned |
| L2-27 | User-level skill and plugin locations | Use the chosen host's supported locations, but include required skill source in the submission. Kimi home-directory paths are not portable deliverables. | Considered |
| L2-28 | Skill metadata, instructions, resources | Define triggers, inputs, steps, and bounded references in each submitted skill; inspect the actual package before claiming it works. | Planned |
| L2-29 | Verify real skill loading from traces | Capture actual host loading/dispatch evidence; a skill file or a report saying it was used is insufficient. No project trace exists yet. | Planned |
| L2-30 | Progressive resource loading | Start each role with its contract and load only relevant evidence. Avoid stuffing lectures or unrelated history into every specialist context. | Planned |
| L2-31 | Different installed skill roles | Select capabilities for actual evidence, writing, and review needs. Do not install a collection of unrelated skills to inflate the project. | Considered |
| L2-32 | Inspect before installing | Installation/reload must follow inspected source and the chosen host's constraints. No final-project plugin has been installed or verified. | Planned |
| L2-33 | Fewer, nonoverlapping, tested skills | Prefer a small task-aligned set with explicit tests. No requirement demands every available skill or a separate skill for trivial arithmetic. | Planned |
| L2-34 | Scaffolding and preservation | The final-project repository is separate; earlier exercises and raw course inputs are preserved. GIT preserves unrelated upstream history. | Applied |
| L2-35 | Conventions, task brief, sources, raw files | RULES, BRIEF, fixture, and RECORD exist. The wider StyleScope product still needs authorized source notes and extended input contracts. | Partial |
| L2-36 | Brainstorm only analysis-changing choices | Keep the owner's chosen StyleScope direction and propose broader style research, portfolio exposure, and declared scenario comparisons. Those analytical capabilities are not implemented yet. | Applied |
| L2-37 | Kimi datasource plugin | The deterministic local prototype does not need that plugin. If external retrieval becomes necessary, choose a verified GPT-compatible route with provenance. | Considered |
| L2-38 | Skills instruct, tools fetch, Python computes | CORE demonstrates the calculation boundary. Reusable instructions, actual retrieval, and coordinated specialist use remain unimplemented. | Partial |
| L2-39 | Labelled static charts from verified data | A chart is optional and must answer the chosen customer question with explicit units/periods. Do not chart the unverified course units for cosmetic completeness. | Considered |
| L2-40 | Interactive HTML and behavior/layout checks | Standalone HTML is a possible customer brief; select it only if interaction adds value. If selected, verify controls, edge states, and layout in a browser. | Considered |
| L2-41 | LaTeX and every-page PDF inspection | PDF remains optional. If used, compile and inspect every generated page; successful compilation alone is not a quality check. | Considered |
| L2-42 | Prose polish without factual drift | Draft and Critic must preserve packet facts, periods, units, missingness, and limitations. No model-written customer output has been tested. | Planned |
| L2-43 | Roadmap/navigation | Introduces knowledge sources; no independent feature. | Background |
| L2-44 | Financial knowledge and internal standards | BRIEF and RULES supply initial standards. The new product needs a concise domain policy and approved source definitions, not an unbounded knowledge base. | Partial |
| L2-45 | Intact originals, extraction, metadata, index | Raw course data is unchanged; CORE records row locations and byte identity. Publication/retrieval metadata and a final-product source register are incomplete. | Partial |
| L2-46 | Scoped collection, verification, updating | Define allowed sources, cutoffs, update triggers, and changed-evidence handling for the new product. No recurring retrieval/update run has occurred. | Planned |
| L2-47 | Exact, semantic, metadata, hybrid retrieval | Small structured inputs can use exact identifiers and metadata. A vector database is unnecessary unless measured retrieval needs justify it. | Considered |
| L2-48 | Retrieve, read, verify, cite | CORE and RECORD link numbers to selected raw rows. External-document retrieval and customer claim citations are not yet a demonstrated chain. | Partial |
| L2-49 | Roadmap/navigation | Transition to the lab; no runtime feature. | Background |
| L2-50 | Technology-peer lab and acceptance | Reuse measurable acceptance, not the companies, peer-comparison question, or lab output. The final product must solve another problem. | Considered |
| L2-51 | Brief, source cutoff, deliverables | BRIEF specifies current observation cutoff, outputs, and limitations. Wider research features need equally explicit source cutoffs and acceptance criteria. | Partial |
| L2-52 | Periods, sources, hand checks, missingness | CORE, TEST, and RECORD demonstrate these checks. The unknown source units remain explicitly unverified rather than a passing claim. | Partial |
| L2-53 | Verified data before presentation and inspection | PACKET is computed before any proposed brief. No report/table/chart cross-check or visual inspection has yet been performed. | Partial |
| L2-54 | Cross-artifact agreement and fix-the-producer | TEST checks saved packet equality and RECORD explains a producer-level portability repair. Prose, table, and HTML agreement still need end-to-end checks. | Partial |
| L2-55 | Save reproducible files, context, Git history | Source, fixture, packet, checks, and genuine commits are saved; RECORD documents a fresh non-shallow local checkout. GIT establishes safe publication. | Applied |
| L2-56 | Roadmap/navigation | Closing transition; no independent feature. | Background |
| L2-57 | A reusable workflow, not a one-off answer | The calculator is rerunnable; a complete submitted agent workflow with prompts, skills, real handoffs, and customer acceptance is still absent. | Partial |

## Lecture 3: 57 pages

| Page | Concept | Application, evidence, or concrete gap | Status |
| --- | --- | --- | --- |
| L3-01 | Lecture introduction | Frames long-running systems; no product feature. | Background |
| L3-02 | Roadmap/navigation | Guides the architecture audit; no runtime feature. | Background |
| L3-03 | Harness, loop, graph | BRIEF outlines a gated loop and dependency graph. No project controller or actual graph execution exists. | Partial |
| L3-04 | Assistance versus persistent governed operation | The present calculator is not an AI-native company workflow. Persistent work, role dispatch, checks, and recovery are explicit remaining gaps. | Planned |
| L3-05 | Humans judge, models propose/critique, code executes | BRIEF allocates those responsibilities. CORE proves calculation only; actual dispatch, review, release, and persistence remain unproved. | Partial |
| L3-06 | Long-horizon capabilities and economics | Measure model calls, time, retries, and owner workload once the workflow runs. Do not assume more agents or longer context improve grading or service quality. | Planned |
| L3-07 | QT demo and an unfavorable conclusion | Transfer honest failure/inconclusive outcomes. Reject the classroom momentum/trading product as the final idea; financial success is not manufactured for presentation. | Considered |
| L3-08 | Roadmap/navigation | Introduces teams; no separate feature. | Background |
| L3-09 | Agent equals model plus harness | A named role file is insufficient. Verify model execution, tool boundary, input/output identity, and saved returns in the chosen host. | Planned |
| L3-10 | One agent by default; teams need a benefit | The final brief requests a team, so use the smallest justified team: production and genuinely independent review. Reconsider the old six-role proposal before building it. | Planned |
| L3-11 | Nine orchestration patterns | Evaluate patterns against dependencies and cost; do not implement all nine as a coverage checklist. The following rows document each disposition. | Considered |
| L3-12 | Gated pipeline | Use verified input before drafting, review before owner acceptance, and acceptance before delivery. No stage may bypass a failed deterministic check. | Planned |
| L3-13 | Independent parallel checks | Parallel reviews are useful only when they inspect the same frozen candidate and contribute distinct checks. Start sequentially if a second reviewer adds no measured benefit. | Considered |
| L3-14 | Routing with ambiguity/fallback | Add routing only for genuinely different input/work types. A single-format prototype can reject unsupported requests explicitly without a model router. | Considered |
| L3-15 | Bounded evaluator-optimizer | Use critique, a limited repair budget, and explicit exhausted/non-release outcomes; this is a proposed product loop, not a passing demonstration. | Planned |
| L3-16 | Plans, prerequisites, replanning | BRIEF records dependencies and exit conditions. The owner's scope clarification corrects the earlier rejection and expands the proposed ambition; no persistent runtime planner is implemented. | Partial |
| L3-17 | Supervisor/workers and context bottlenecks | Use a thin coordinator only if required by the host/team; keep evidence on disk and role context bounded. Avoid adding a supervisor tier by habit. | Considered |
| L3-18 | Delegation versus transfer of ownership | Give bounded tasks and return schemas; the owner retains scope and release authority. Verify actual dispatch/return and who may change durable state. | Planned |
| L3-19 | Evidence-based bounded debate | Independent critique plus explicit evidence is enough for the initial prototype. Add debate only for a demonstrated unresolved judgment conflict. | Considered |
| L3-20 | Lead-push versus task-board-pull swarm | A small explicit pipeline fits the expected workload. A swarm/task-board scheduler adds unnecessary coordination and recovery complexity. | Considered |
| L3-21 | Cost, latency, predictability tradeoffs | Choose architecture using observed run cost, elapsed time, review value, and recovery complexity, rather than maximising the number of agents. | Planned |
| L3-22 | QT Generator/Critic loop and hard gates | Transfer frozen evidence, critique, repair caps, and non-success outcomes. QT's two-clean-round policy is a considered reference choice, not a final-brief mandate. | Planned |
| L3-23 | Isolated specialists and complete review join | Verify fresh independent reviewer context and require all chosen reviews before release. Sanitized actual identities/returns must establish this. | Planned |
| L3-24 | Composed architecture and shared identities | Bind run, input, candidate, request, review, and system version so a return cannot approve another artifact. The full identity contract does not yet exist in code. | Planned |
| L3-25 | Roadmap/navigation | Moves to implementation; no runtime feature. | Background |
| L3-26 | Extend host, embed SDK, or build engine | Prefer the lowest-cost verified integration with existing GPT/VS Code capabilities. A custom platform is unjustified until native integration proves insufficient. | Considered |
| L3-27 | Markdown guides; Python enforces | RULES and BRIEF document intent; CORE computes. No Python controller currently enforces role budgets, review gates, or release. | Partial |
| L3-28 | State, durable evidence, procedures, active context | Separate disposable execution state from retained evidence and reusable instructions. The repository ignore rules exist; persistent workflow state does not. | Partial |
| L3-29 | Permissions, hooks, gates are different | Verify host permissions separately from controller acceptance gates; a written prohibition or convenient hook is not enforcement. | Planned |
| L3-30 | Checkpoints, traces, one writer, revisions | Implement a single state writer with revision checks, atomic checkpoints, and inspectable events; test interruption at the write/return boundary. | Planned |
| L3-31 | Time, attempt, review caps; exhaustion | Enforce bounded attempts and costs with explicit terminal outcomes. The old numerical caps in BRIEF are proposals requiring a smaller-product review. | Planned |
| L3-32 | Deliver the exact reviewed artifact | Freeze candidate and evidence identities; bind reviews/owner approval to a delivery manifest. CORE's input digest alone does not establish this chain. | Planned |
| L3-33 | Pause, crash, and terminal outcomes | Represent planned pause, unexpected interruption, and completed/blocked/exhausted states distinctly; do not call all of them a resumable success. | Planned |
| L3-34 | Reconciliation before resume | Check pending work, returned artifacts, state revision, request identity, and system version before restarting. Demonstrate no duplicate work or stale acceptance. | Planned |
| L3-35 | Roadmap/navigation | Introduces improvement; no separate feature. | Background |
| L3-36 | Observed weakness and scoped improvement | Select a real recurring weakness after a genuine run; retain fixed acceptance and separate development/reserved cases. Do not fabricate an improvement story. | Planned |
| L3-37 | Evaluate exact diff and adopt or retain | Compare baseline and candidate, review the exact change, and retain baseline if evidence is weak. Owner adoption is separate from approving a customer output. | Planned |
| L3-38 | Regression monitoring and rollback | Version an adopted workflow change, rerun relevant cases, and demonstrate restoration of the prior version. No Evo or rollback run exists. | Planned |
| L3-39 | Roadmap/navigation | Moves to reusable packaging; no runtime feature. | Background |
| L3-40 | Reusable firm engine versus client run | Keep future prompts/controller/source rules separate from a particular customer's input and delivery evidence. The current reusable calculator is only a small foundation. | Partial |
| L3-41 | Plugin commands, skills, roles, resources, tests | Submit whatever package source the chosen host actually needs. A plugin is optional as packaging, but executable role/skill integration and supporting files are necessary. | Planned |
| L3-42 | Kimi plugin registration and reload | Kimi registration is not selected. If a GPT-host extension is used, verify its actual supported registration/reload/version behavior instead. | Considered |
| L3-43 | Scaffold, build, test, reload, run, version | Verify each applicable step on the chosen integration; do not claim installation from a source file alone. No project extension has passed these checks. | Planned |
| L3-44 | Full architecture including Evo | BRIEF diagrams the intended flow and improvement boundary. Actual StyleScope role contracts, implementation, and run evidence remain outstanding. | Partial |
| L3-45 | Git-safe source versus secrets/runtime data | Ignore rules exclude environment/configuration, keys, logs, state, and archives. RULES and GIT keep private session memory out; selected sanitized evidence is retained deliberately. | Applied |
| L3-46 | Plan and owner review before build | BRIEF exists and the owner selected StyleScope. Wider analytics and a justified team/controller contract remain proposed before the long-running build. | Partial |
| L3-47 | Build, tests, diff, reload, version check | RECORD proves focused calculator tests and fresh-checkout reproduction. Host reload/version and agent integration checks remain unperformed. | Partial |
| L3-48 | Actual delegated momentum-demo run and disk evidence | Transfer real model-backed dispatch and inspectable artifacts to StyleScope without copying the momentum demo product. No such final-product run exists. | Planned |
| L3-49 | Fresh-session reconciliation and recovery demo | Interrupt a real run, resume in fresh context from durable state, and verify no duplicate delivery. A fresh calculator checkout is not this demonstration. | Planned |
| L3-50 | Evidence-backed Evo adopt-or-retain | Record an observed weakness, actual candidate comparison, independent evaluation, and an adoption/retention decision with version evidence. | Planned |
| L3-51 | Roadmap/navigation | Introduces broader implications; no additional feature. | Background |
| L3-52 | Unbundle routine work, retain judgment | Put repeatable evidence assembly/checking in the service and keep customer priorities and consequential decisions with the owner. Validate usefulness on a realistic case. | Planned |
| L3-53 | Continuous monitoring and converging public signals | Choose recurring operational usefulness and explicit update rules; do not promise alpha or future investment performance from public inputs. No monitoring run exists. | Planned |
| L3-54 | Works, is checkable, improves | CORE/TEST/RECORD establish a checkable calculator only. A functioning agent service and evaluated reusable improvement are outstanding. | Partial |
| L3-55 | Reusable systems scale coverage | Make one complete case repeatable before expanding customers, sources, or UI. Scalability is an ambition until execution evidence supports it. | Planned |
| L3-56 | Delegated routine work, human framing/decision | The proposed handoffs support evidence assembly and review while reserving scope and release. Actual owner acceptance and useful delivery remain unproved. | Planned |
| L3-57 | Closing human-judgment principle | Retain the owner as accountable decision-maker. This principle informs permissions and product framing rather than adding another agent. | Background |

## Final-project brief: separate acceptance checklist

| Required outcome | Current evidence and remaining work |
| --- | --- |
| Own AI-native company, named customer, useful product, ambitious scope | StyleScope is selected; its customer and broader analytical goals are documented. The complete research product remains to be implemented and evaluated. |
| Annotated team/workflow diagram and design explanation | Proposed diagram and contracts exist in BRIEF; revise for the selected minimal team and implement them. |
| Role inputs, outputs, tools, skills, knowledge, permissions | Proposed contracts exist; submitted configurations and real isolated model runs are missing. |
| Judgment versus deterministic calculations, controller rules, owner decisions | Documented; calculation is implemented, controller/agent/owner gates are not. |
| Repeatable long-running workflow that can improve | Rerunnable calculator only. Actual update, interruption/recovery, bounded failure, and evaluated Evo evidence are missing. |
| Working prototype source, prompts, skills, configuration, inputs/outputs | Calculator, synthetic input, packet, and tests exist. Supporting team components and customer deliverable remain missing. |
| Root README, student identity, setup, file guide, repository link | README exists with setup/file guide; confirmed student name/ID are still missing. |
| Meaningful commits and complete local history | Genuine development commits are preserved; GIT establishes a dedicated branch without rewriting upstream. |
| Final committed ZIP including actual hidden Git history, reviewable offline | Not created. Package only after completion and identity confirmation; inspect extracted files/history and rerun offline checks. |

The brief does not prescribe a particular agent count, investment return, plugin, report page length, or detailed scoring rubric. A clean calculator test suite does not satisfy the remaining workflow requirements.

## Previously considered alternatives

These alternatives were considered before the owner clarified the originality boundary and selected StyleScope. They are not the active direction, implemented products, or claims of market novelty.

| Candidate | Customer and recurring decision | Inputs and deterministic core | Useful agent work and evidence | Effort |
| --- | --- | --- | --- | --- |
| CashGuard | A student deciding whether committed bills leave enough cash before the next income date | Opening balance, dated income/bills, protected cash reserve; daily projected balance, lowest balance/date, reserve shortfalls | Explain which commitments cause a shortfall, check dates/assumptions, prepare a reviewed action brief; owner chooses any action | Lowest: simple synthetic schedules, hand-checkable arithmetic, natural update/recovery cases |
| FeeLens | A small investor checking whether broker charges match their fee schedule | Stated fee rules and transaction/statement CSV; expected versus charged fees with explicit rounding and exceptions | Classify unmatched charges, request missing evidence, independently review a discrepancy packet | Medium: fee tiers, currencies, and exceptions need tighter scope |
| InvoicePulse | A student club treasurer deciding which overdue invoices to follow up | Invoice/due/payment dates; outstanding amounts, aging, and projected receipts without invented collection probabilities | Draft evidence-linked follow-up priorities and review disputed/partial payments; no automatic messages | Low to medium: more reconciliation cases than CashGuard |

The owner prefers StyleScope and asks for meaningful analytical ambition rather than minimizing effort at the expense of scope. Keep the existing tested foundation and build toward the broader research goals in BRIEF; do not switch products solely because an elementary formula also appears in a notebook.
