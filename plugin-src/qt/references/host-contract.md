# Host/controller wire contract

The parent session supplies native observations. Worker output cannot establish its own task identity. Supported evidence sources are `kimi-native` and `copilot-native`, selected explicitly in the project policy. Python does not call a model provider. Constructed parser tests establish validation behavior separately from actual host execution.

For Copilot, retain the genuine `session.start`, owning `tool.execution_start`, `subagent.started` and matching terminal event. The session ID must match the project. Parent identity comes from the owning tool event's `agentId`, or the session ID for root-owned calls. Event `parentId` is chronological linkage and must never be interpreted as agent ancestry. The owning task prompt must include the exact QT marker. The terminal event must bind the same agent and tool call. Preserve `interactionId` as task ID when supplied, otherwise use JSON `null`. A running observation must be captured before a terminal event. Both adapters preserve the same controller acceptance and independent-review requirements.

All commands run `py -3.14 <package>\scripts\qt.py COMMAND --project <absolute-project>`; mutation commands require `--revision N`. `init --config PATH --host-session ID --root-agent ID` creates a run. `next` returns eligible saved jobs. `begin --job ID --observation PACKET --revision N` binds the real running host task and allocates one operational attempt. The returned job includes its attempt ID and complete worker-output envelope. `accept --job ID --result JSON --observation PACKET --revision N` accepts one completed return. `fail --job ID --observation PACKET --reason TEXT --revision N` records an observed failure. `recover --observations JSON --revision N` accepts an array of current host packets. `status`, `version`, and `verify` are read-only. `pause`, `resume`, `cancel`, `finalize`, and `update` are revision-bound. `dispatch` aliases `begin`; `start` aliases `init`.

The host-observation JSON has exactly these fields:

```json
{
  "schema_version": 1,
  "source": "kimi-native",
  "session_id": "actual-root-session",
  "agent_id": "actual-native-worker-agent",
  "task_id": null,
  "parent_agent_id": "actual-root-or-lead-agent",
  "role": "qt-data",
  "request_id": "from-job",
  "candidate_id": "from-job",
  "stage_id": "from-job",
  "status": "running",
  "transcript": {"path": ".qt/host/copied-observation.json", "sha256": "sha256-of-exact-copied-native-evidence"}
}
```

Paths are project-relative with either separator; transcript evidence must be an existing non-redirected project file. The host must save a genuine native event/transcript observation separately from the worker return and packet. The controller verifies the transcript bytes, observed status, immutable session/agent/parent identity, freshness and role/stage binding; it does not authenticate a host or infer fields from worker prose. Foreground Agent has an `agent_id` but no task ID: use JSON `null`, never invent a task ID. Background task IDs, when available, are retained and checked. Durable host evidence must corroborate the parent-child relationship, not just the foreground summary. `constructed-test` is accepted only under the explicitly configured test policy and can never yield a native-evidence delivery. The parent native adapter owns copying the actual installed runtime journal. Every native Agent description must contain `QT/{request_id}/{candidate_id}/{stage_id}/{role}` with expanded job values. The parser requires one matching spawn, exact role, parent and task ID, an owning tool call and matching terminal status. A running observation cannot include a recorded terminal event. Native events have no session field, so journal-to-session linkage remains a parent attestation. Local filesystem access is a trust boundary. Do not translate synthetic packets into a claim of genuine delegation.

Generator and Critic leads bind to the root host agent. Specialists bind to their currently running lead agent. A new Critic agent ID is mandatory in every round, and every worker agent ID is globally unique within the run. Leads remain running while specialists return. After `begin` on a lead, `next` exposes its children. Integrating a lead before all its children are accepted is rejected. The lead must provide the exact controller envelope to its specialists and return its own result only after all specialist receipts exist. Native durable `subagent.spawned` events expose `subagentId`, `parentAgentId`, `parentToolCallId`, optional `parentToolCallUuid`, `callerAgentId`, `subagentName`, optional `taskId`; completion/failure events corroborate status. A host extractor maps the actual observed fields into this packet and retains their exact source bytes. This wire contract does not assert that an extractor has been executed.

Worker results have exactly `request_id`, `candidate_id`, `role`, `round`, `stage_id`, `attempt_id`, `package_version`, `artifacts`, and `payload`. `package_version` is the job's `{version,sha256}` pair. Artifacts are `{path,sha256}` records. Generator specialists provide `{summary,evidence}`. The Generator lead provides `{bundle,summary,resolved_findings}`, where every resolved finding is exactly `{id,resolution}` with nonempty text. Pass the same array through numerical `--resolutions PATH` so the frozen report reproduces the repair disclosure. All critics provide `{verdict,findings,summary}`; each finding has `{id,severity,artifact,detail}` and severity `BLOCKING`, `MAJOR` or `MINOR`. The Critic lead must include every specialist finding unchanged. An `ACCEPT` verdict cannot contain blocking/major findings. Candidate numerical production is `scripts\numerical.py --config <config> --output <project>\.qt\work\<candidate-id>` and is rerun by the gate, never trusted merely because a worker says tests passed.
