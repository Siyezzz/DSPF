# Repository file guide

This guide covers every file tracked in the project at commit `b8f05b2`. It follows the repository tree. Files added in later commits retain the same directory and naming conventions. Folder links describe groups. Each listed file has its own purpose.

## Repository root

| File | Purpose |
| --- | --- |
| `.gitattributes` | Preserves required line endings and binary classifications across Git checkouts, including released report bytes. |
| `.gitignore` | Excludes Python caches, environments, local settings, working state, unapproved deliveries and identity archives. |
| `AGENTS.md` | Records the project’s shareable engineering conventions. |
| `README.md` | Main reader entry. Introduces Tiltwise, runs the offline demonstrations, maps the folders and states dependencies. |
| `company.json` | Machine-readable mandate, reviewer identities, review-round limit and workflow budgets. |

## `.github/agents/`

| File | Purpose |
| --- | --- |
| `tiltwise-analyst.agent.md` | Interprets the deterministic input packet, distinguishes observed calculations from assumptions, and returns evidence-linked findings. |
| `tiltwise-writer.agent.md` | Turns accepted analyst output into a customer brief whose claims cite exact calculations and preserve limitations. |
| `tiltwise-evidence-critic.agent.md` | Independently checks candidate claims, periods, units, values, source links and supporting artifacts. |
| `tiltwise-controls-critic.agent.md` | Independently checks mandate boundaries, risk language, caveats and research-only controls. |
| `tiltwise-operations.agent.md` | Guides status, pause/resume, recovery and release tasks without altering saved controller state. |
| `tiltwise-improvement-evaluator.agent.md` | Evaluates proposed company-workflow changes against held-out cases and preserves owner control over adoption. |

## `.github/extensions/tiltwise/`

| File | Purpose |
| --- | --- |
| `extension.mjs` | Registers the Tiltwise commands and tools with the configured Copilot host and connects requests to the Python controller. |

## `.github/skills/`

| File | Purpose |
| --- | --- |
| `evidence-integrity/SKILL.md` | Teaches roles to preserve source identity, trace each claim and distinguish data from interpretation. |
| `improvement-evaluation/SKILL.md` | Provides the separate workflow for capturing, comparing and governing proposed system improvements. |
| `independent-review/SKILL.md` | Defines independent critic checks, severity, evidence references and clean-pass conditions. |
| `portfolio-brief/SKILL.md` | Guides financial interpretation and customer-facing explanations based on available evidence. |
| `workflow-recovery/SKILL.md` | Defines safe interruption handling and resumption from persistent controller state. |

## `docs/`

| File | Purpose |
| --- | --- |
| `company.md` | Product brief covering the customer, problem, value, analytics, mandate and operating model. |
| `workflow.md` | Annotated workflow diagram and role contracts, dependencies, inputs, outputs, skills, knowledge and permissions. |
| `submission.md` | Maps the assessment criteria to submitted product and evidence. |
| `file-guide.md` | This complete tracked-file inventory and dependency map. |
| `verification.md` | Dated check results, model-execution evidence, reproduction checks and their exact limitations. |
| `corrected-research.md` | Records how flawed monthly drafts were held, corrected, independently rerun, released and recovered. |
| `focus-range-v1/README.md` | Explains the preregistered analyst schema change, comparison outcomes and absence of a demonstrated reliability gain. |
| `focus-range-v1/boundary-source-2022-11-baseline.raw.txt` | Saved complete raw baseline model response for the boundary-source case. |
| `focus-range-v1/boundary-source-2022-11-proposed.raw.txt` | Saved complete raw proposed response for the same boundary-source case. |
| `focus-range-v1/ordinary-percent-2024-02-baseline.raw.txt` | Saved complete raw baseline model response for the ordinary percent-unit case. |
| `focus-range-v1/ordinary-percent-2024-02-proposed.raw.txt` | Saved complete raw proposed response for the same ordinary case. |
| `focus-range-v1/bundle.json` | Hash index binding saved inputs, baseline/proposed outputs, schemas and comparison records. |
| `focus-range-v1/candidate.diff` | Exact small schema change evaluated in the experiment. |
| `focus-range-v1/manifest.json` | Declares experiment identity, cases, versions and required-file hashes. |
| `focus-range-v1/schema-baseline.json` | Original analyst response schema before the evaluated change. |
| `focus-range-v1/schema-proposed.json` | Proposed schema with the limited focus-metric size bounds. |
| `released/README.md` | Index and provenance summary for the accepted monthly product outputs. |
| `released/2026-09/brief.md` | September customer brief in readable Markdown. |
| `released/2026-09/brief.html` | Original released HTML report bytes bound by the monthly manifest. |
| `released/2026-09/candidate.json` | Exact frozen September report and claim candidate. |
| `released/2026-09/manifest.json` | Hashes and release metadata for September output artifacts. |
| `released/2026-09/reviews.json` | Four critic returns comprising two rounds of two independent reviewers. |
| `released/2026-09/reading.html` | Browser-friendly presentation rendering of the September report and its 144-entry calculation registry. |
| `released/2026-09/rendition.json` | Candidate, source and rendering hashes plus tool version for September presentation. |
| `released/2026-10/brief.md` | October customer brief in readable Markdown. |
| `released/2026-10/brief.html` | Original released HTML report bytes bound by the monthly manifest. |
| `released/2026-10/candidate.json` | Exact frozen October report and claim candidate. |
| `released/2026-10/manifest.json` | Hashes and release metadata for October output artifacts. |
| `released/2026-10/reviews.json` | Four critic returns comprising two rounds of two independent reviewers. |
| `released/2026-10/reading.html` | Browser-friendly presentation rendering of the October report and its 144-entry calculation registry. |
| `released/2026-10/rendition.json` | Candidate, source and rendering hashes plus tool version for October presentation. |
| `git-workflow.md` | Safe branch, commit, push and history-preserving packaging instructions. |
| `lecture-application-audit.md` | Maps design practices to specific code and evidence. This is an engineering applicability record, not a product result. |
| `legacy-foundation-2026-12-21.md` | Preserves dated test and design evidence for the earlier calculator milestone. |
| `plans/task.md` | Historical scoped implementation plan and completion boundaries for the company and QT work. |

## `examples/`

| File | Purpose |
| --- | --- |
| `mandate.json` | Current reusable research request with six sleeve weights, benchmark weights and declared conditional scenarios. |
| `mandate-2026-09.json` | Preserved September-specific request and historical inputs for that delivered period. |
| `synthetic-2020-02.json` | Saved synthetic company-service packet used to test output validation and calculation behavior. |

## `src/`

| File | Purpose |
| --- | --- |
| `acquire.py` | Acquires and normalizes the external monthly French Data Library source into a private, manifested snapshot. |
| `analytics.py` | Deterministic Decimal calculations for returns, exposures, benchmark comparisons, risk and conditional scenarios. |
| `style_snapshot.py` | Small original style-spread calculator, retained as a reproducible foundation with its own CLI. |
| `tiltwise.py` | Main durable controller, evidence/job protocol, request intake, acceptance, candidate review, release and private packaging command. |
| `qt_runtime.py` | Shared state, attempt limits, deadlines, pause/resume and cancellation for the company's normal service workflow. |
| `qt_evolution.py` | Captures company research-run evidence and governs evaluated changes to the portfolio-service workflow. |
| `verify_delivery.py` | Reproduces a complete private released export and validates identities, metrics, reviews, receipts and files. |
| `verify_repository.py` | Checks Python syntax/comment policy, Git whitespace/history integrity and optional extension syntax across `src/`, `tests/` and `plugin-src/qt/`. |

## `tests/`

| File | Purpose |
| --- | --- |
| `fixtures/portfolios.csv` | Small synthetic monthly six-portfolio panel for calculator and service tests. |
| `test_acquire.py` | Covers parsing of the supported monthly provider table and rejection of malformed source updates. |
| `test_analytics.py` | Checks exact arithmetic, units, return/risk calculations and conditional scenario contracts. |
| `test_style_snapshot.py` | Checks the foundational spread calculation, chronology, input rejection and CLI repeatability. |
| `test_qt.py` | Checks attempt budgets, deadlines, pause/resume, idempotency, cancellation, provenance and linked updates. |
| `test_qt_evolution.py` | Checks frozen company-workflow evolution captures, preregistered cases, retention, adoption and rollback gates. |
| `test_workflow.py` | Exercises the end-to-end Tiltwise controller, financial interpretation contract, independent reviews, exports, recovery, packaging and version binding. |
| `qt_extension.test.mjs` | Uses a constructed host harness to test extension registration, command schemas and controller handoffs. It is not fresh model execution. |

## `plugin-src/qt/`

This is a separate standalone Kimi plugin and a supplemental quantitative research experiment. Its independent synthetic strategy output does not replace the released portfolio-review product.

| File or group | Purpose |
| --- | --- |
| `README.md` | Describes the standalone strategy, assumptions, offline demo and native package boundaries. |
| `kimi.plugin.json` | Declares the QT plugin version and entry directories for commands, skills and profiles. |
| `commands/start.md` | User-facing instructions for opening a new QT research run. |
| `commands/evo.md` | User-facing entry for experimental system-evidence capture. |
| `skills/start/SKILL.md` | Stepwise host procedure for dispatching, accepting, reviewing and recovering a QT research run. |
| `skills/evo/SKILL.md` | Honest boundary for experimental capture-and-retain Evo. |
| `agents/qt-generator.md` | Generator lead contract and three delegated build specialists. |
| `agents/qt-data.md` | Data specialist contract for provenance, schema and temporal availability. |
| `agents/qt-features.md` | Point-in-time feature and lag alignment specialist. |
| `agents/qt-backtest.md` | Backtest and numerical reporting specialist. |
| `agents/qt-critic.md` | Fresh Critic lead contract and four parallel review specialists. |
| `agents/qt-data-evidence.md` | Data integrity, claim matching and look-ahead review contract. |
| `agents/qt-robustness.md` | Sensitivity, multiple-testing and holdout review contract. |
| `agents/qt-execution.md` | Trade-lag, sizing, liquidity and cost review contract. |
| `agents/qt-risk-controls.md` | Mandate, exposure, drawdown, disclosure and no-trading review contract. |
| `references/host-contract.md` | Exact job/return formats, package hash binding, controller ordering and native-journal boundary. |
| `references/roles.md` | Role allocation matrix including permissions, tools, handoffs and required evidence. |
| `references/evolution.md` | Captures the current experimental Evo behavior and explicitly distinguishes it from an implemented native model comparison. |
| `examples/synthetic-bars.csv` | Invented two-symbol monthly adjusted-price and volume input for deterministic engine demonstrations. |
| `examples/synthetic-config.template.json` | Reproducible synthetic mandate, splits, fees, sizing and stress conditions. |
| `runtime/__init__.py` | Package marker for QT runtime imports. |
| `runtime/common.py` | Canonical JSON, hashing, atomic writes, path safety and single-writer locks. |
| `runtime/config.py` | Strict configuration and dataset validation, availability timestamps and immutable source-hash checks. |
| `runtime/strategy.py` | Deterministic lagged momentum selection with stable tie ordering and portfolio weights. |
| `runtime/backtest.py` | Cash/lot accounting, fees, tax, slippage, fills, equity curve, split metrics and declared stresses. |
| `runtime/numerical.py` | Builds frozen trial/report bundles and reproduces every artifact for acceptance. |
| `runtime/gates.py` | Job envelopes, specialist coverage, review findings and clean full-round manifest prerequisites. |
| `runtime/host.py` | Reads Kimi subagent journal events to corroborate agent identity and terminal outcomes against supplied packets. |
| `runtime/controller.py` | Persistent research state machine, dispatch attempts, deadlines, candidate freezing, review routing, recovery and final output. |
| `runtime/evolution.py` | Experimental project-evidence capture and retain decision. Model-job recording, review, adoption and rollback are intentionally disabled. |
| `scripts/check.py` | Discovers and runs the standalone QT standard-library tests. |
| `scripts/demo.py` | Copies synthetic example inputs into a new project without overwriting existing data. |
| `scripts/numerical.py` | CLI for deterministic calculations, optional finding resolution disclosures and exact reproduction inputs. |
| `scripts/qt.py` | CLI for QT controller state transitions, evidence packets, status, recovery and Evo capture. |
| `scripts/run_demo.py` | One-command offline flow that creates inputs, calculates and independently verifies all trials, and stores a success result. |
| `tests/__init__.py` | Package marker for standalone QT unit discovery. |
| `tests/test_numerical.py` | Tests finance arithmetic, lag, data boundaries, deterministic bundles and offline-demo persistence. |
| `tests/test_controller.py` | Tests constructed specialist teams, revisions, frozen delivery, repair, deadlines and recovery behavior. |
| `tests/test_host.py` | Tests native journal parsing and its role, parent, task, request and terminal checks with synthetic events. |
| `tests/test_evolution.py` | Tests capture, lock, hash, case and retain guards. Disabled native receipt/adoption routes are checked to stay disabled. |

## Dependency map

1. `README.md` points to this guide and the product's customer deliverables.
2. `company.json`, agent prompts and skills define the application boundary. The extension invokes `src/tiltwise.py`; the Python controller invokes `src/analytics.py` and persists each run beneath private `.tiltwise/`.
3. `examples/mandate.json` plus a compatible source CSV feed acquisition or intake. Analysis evidence is deterministic. Model roles interpret and review that evidence. Release requires a fixed-candidate clean-review gate and owner decision.
4. `docs/evidence/released/` contains the selected accepted output. Its manifests bind saved product artifacts. `docs/verification.md` and `docs/evidence/corrected-research.md` give corresponding execution history.
5. Tests use small local synthetic fixtures. The private source archive and complete role traces do not ship as public sample inputs.
6. `plugin-src/qt/` is a separate experiment. It reuses no company-service financial returns or private sources and does not establish a second accepted product workflow.
