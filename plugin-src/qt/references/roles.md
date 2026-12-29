# QT native role contracts

These profiles use Kimi native agent profile frontmatter with `name`, `description`, and `tools`. Their installed profile schema treats `tools` as an optional allowlist of tool names. Only `qt-generator` and `qt-critic` include `Agent` in the tool allowlist. Their separate `subagents` allowlists name exactly `qt-data`, `qt-features`, `qt-backtest` and `qt-data-evidence`, `qt-robustness`, `qt-execution`, `qt-risk-controls`, respectively. Every specialist declares `subagents: []`, explicitly denying nested delegation. Kimi checks both possession of `Agent` and the caller's `subagents` allowlist. Each profile description requires the exact marker template `QT/{request_id}/{candidate_id}/{stage_id}/{role}` in the native Agent description used for dispatch. Replace each placeholder with the exact values from that controller job. Kimi's native spawn journal description must contain that expanded marker. Tool availability does not bypass the controller's job, evidence, or path scope.

## Dispatch contract

The main Kimi session is the Orchestrator. It reads controller state, checks eligibility and budgets through the CLI, dispatches a native profile with its exact controller job brief and result envelope, captures genuine host evidence, and routes returns. The controller's `begin` mutation binds a real running native task and allocates an attempt. Only after native completion does the Orchestrator save a separate real completion observation and call `accept`. Acceptance validates identity, envelope, stage, artifact existence and hashes, path scope, and applicable gates before recording a receipt. A native return is not an accepted result. Do not claim native execution or acceptance without the actual event and controller output.

The expected worker result has exactly these top-level fields:

```json
{
  "request_id": "controller value",
  "candidate_id": "controller value",
  "role": "controller value",
  "round": 1,
  "stage_id": "controller value",
  "attempt_id": "controller value returned by begin",
  "package_version": {"version": "controller value", "sha256": "controller value"},
  "artifacts": [{"path": ".qt/work/candidate/stage/artifact.json", "sha256": "hash of actual bytes"}],
  "payload": {}
}
```

This is a schema illustration only. Never submit it as an observation or result. Copy every identity and version field from the actual controller job and `begin` response. The artifact entry must point to a real file under the job's exact output prefix. The controller observation is a different JSON object described in `host-contract.md`, with actual native identity, parent, status, session, transcript path, and transcript hash. A foreground task can have a null task ID. Never create synthetic values to make a transition pass. For native evidence, the transcript path must identify the native journal file whose exact bytes match the packet SHA-256. The parent Orchestrator selects and links that journal source and supplies the run session attestation because native journal events have no session field. The journal must contain exactly one `subagent.spawned` for the observed agent. Its `parentAgentId`, `subagentName`, and `taskId` must match the packet's parent, role, and task ID, and its nonempty `parentToolCallId` is the owning dispatch call. Its `description` must contain the expanded `QT/{request_id}/{candidate_id}/{stage_id}/{role}` marker. Later journal events for that agent may contain at most one terminal event. A `running` observation requires no terminal event. A `completed`, `failed`, or `cancelled` observation requires the matching actual terminal event after spawn. Missing or conflicting terminal evidence cannot be supplied from worker prose or guessed status. No event session field is expected or fabricated.

Each role may write only within `.qt/work/<candidate_id>/<stage_id>/` for its own job. Generator specialists do not write to each other's stage directories. Critics write review artifacts in their own stage only. Critics do not modify strategy code or numerical outputs. Raw inputs and `.qt/state.json` are not worker write targets. The lead receives child outputs through controller-accepted receipts, not by treating unverified prose as accepted evidence.

## Generator team

| Profile | Responsibility | Result payload |
| --- | --- | --- |
| `qt-generator` | Coordinate data, features, and backtest specialists. Integrate accepted outputs, run its own reported checks, and submit a candidate bundle. | `bundle`, `summary`, `resolved_findings` as `{id,resolution}` objects |
| `qt-data` | Verify schema, time/calendar order, missingness, input provenance/hashes, and sample boundaries without changing raw inputs. | `summary`, `evidence` |
| `qt-features` | Implement or inspect point-in-time features and signals with explicit lag alignment and document assumptions. | `summary`, `evidence` |
| `qt-backtest` | Connect candidate signals to package deterministic calculations and report actual outputs, stress evidence, and limitations. | `summary`, `evidence` |

The Generator lead's native task must be running before its child jobs become eligible. It stays running while children execute. The Orchestrator accepts each child separately before the lead integrates. Lead-reported tests do not replace controller gates. A successful worker result is not proof that the controller passed those gates.

## Critic team

| Profile | Responsibility | Result payload |
| --- | --- | --- |
| `qt-critic` | Independently coordinate all four critics and merge their findings without omission or alteration. Use a fresh native lead identity each round. | `verdict`, `findings`, `summary` |
| `qt-data-evidence` | Audit point-in-time integrity, bias, provenance, and exact report-to-computed-artifact consistency. | `verdict`, `findings`, `summary` |
| `qt-robustness` | Audit sensitivity, subperiod/out-of-sample behavior, full trial disclosure, and multiple-testing risks. | `verdict`, `findings`, `summary` |
| `qt-execution` | Audit signal/fill timing, sizing and liquidity, turnover, cost stress, and delayed execution. | `verdict`, `findings`, `summary` |
| `qt-risk-controls` | Audit drawdown, concentration, cash/exposure limits, mandate compliance, limitations, and non-trading boundaries. | `verdict`, `findings`, `summary` |

Each critic finding has exactly `id`, `severity`, `artifact`, and `detail`. Severity is `BLOCKING`, `MAJOR`, or `MINOR`; `artifact` must identify a file in the exact frozen candidate. The Critic lead preserves specialist findings exactly. `ACCEPT` cannot include blocking or major findings and cannot overrule a specialist `REVISE`. Each review round uses a fresh full critic run over the gated candidate. Controller policy determines repair routing and required clean reviews.

On a repair round, the Generator lead's `resolved_findings` payload is an array with exactly one object per open finding. Each object has exactly `id` and `resolution`. The ID must match an open finding exactly, and `resolution` must be nonempty explanatory prose backed by the repaired candidate artifacts. Do not use ID strings alone. The numerical producer and `verify_bundle` consume these same objects. Invoke `scripts\numerical.py --config <config> --output <output-dir> --resolutions <json-path>` with a JSON file containing the objects when resolutions apply. Do not report use or success unless the installed parser and actual output confirm it.

## Evo implementation status

The current `runtime/evolution.py` implementation is experimental and capture-and-retain only. Capture freezes explicitly selected project state, trace, artifact hashes, package identities, and plan data. It limits changes to at most three Markdown/text files on allowed surfaces. `evaluate` returns ineligible because native host execution and independent evidence verification are unavailable, and it creates no execution jobs or test/model runs. Comparison receipt recording and independent review methods raise `QTError`. A retain decision is supported. Adoption, rollback, and installation repair are disabled pending verified native evidence and a cross-platform package transaction. These methods cannot be represented as completed by any role or Orchestrator.

The required future sequence remains unimplemented: execute baseline and candidate on development, reserved, and regression cases with native evidence; record independently corroborated results; obtain fresh independent review; obtain the human decision; then perform transactional adoption or retain and verify rollback/repair. Treat those steps as requirements only. Never claim evaluation, review, publication, installation, or rollback from a capture, a plan, a job description, or a retain-only decision.
