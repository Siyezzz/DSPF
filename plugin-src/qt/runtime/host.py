import json

from .common import QTError, require


def marker(packet):
    return "QT/" + "/".join(packet[key] for key in ("request_id", "candidate_id", "stage_id", "role"))


def _read_events(path):
    events = []
    try:
        with path.open(encoding="utf-8") as stream:
            for line in stream:
                if line.strip():
                    event = json.loads(line)
                    require(isinstance(event, dict), "native journal event must be an object")
                    events.append(event)
    except (ValueError, UnicodeError) as error:
        raise QTError("cannot parse native host evidence") from error
    return events


def _corroborate_kimi(events, packet):
    spawned = [(index, event) for index, event in enumerate(events) if event.get("type") == "subagent.spawned" and event.get("subagentId") == packet["agent_id"]]
    require(len(spawned) == 1, "native evidence must corroborate exactly one agent spawn")
    position, spawn = spawned[0]
    require(spawn.get("parentAgentId") == packet["parent_agent_id"], "native evidence does not corroborate parent identity")
    require(spawn.get("subagentName") == packet["role"], "native evidence does not corroborate role")
    require(spawn.get("taskId") == packet["task_id"], "native evidence does not corroborate task identity")
    require(marker(packet) in spawn.get("description", ""), "native spawn description must corroborate exact request/candidate/stage")
    require(isinstance(spawn.get("parentToolCallId"), str) and spawn["parentToolCallId"], "native spawn lacks owning tool call")
    terminal = [event for index, event in enumerate(events) if index > position and event.get("subagentId") == packet["agent_id"] and event.get("type") in ("subagent.completed", "subagent.failed", "subagent.cancelled")]
    require(len(terminal) <= 1, "native evidence has conflicting terminal events")
    if packet["status"] == "running":
        require(not terminal, "native evidence already records a terminal task")
    else:
        require(packet["status"] in ("completed", "failed", "cancelled") and len(terminal) == 1 and terminal[0]["type"] == "subagent." + packet["status"], "native evidence does not corroborate terminal status")
    return {"spawn_tool_call_id": spawn["parentToolCallId"], "session_attestation": "parent-supplied journal source; event format has no session field"}


def _corroborate_copilot(events, packet):
    sessions = [event for event in events if event.get("type") == "session.start"]
    require(len(sessions) == 1, "Copilot evidence requires exactly one session start")
    session_id = sessions[0].get("data", {}).get("sessionId")
    require(isinstance(session_id, str) and session_id == packet["session_id"], "Copilot session identity mismatch")
    spawned = [(index, event) for index, event in enumerate(events) if event.get("type") == "subagent.started" and event.get("agentId") == packet["agent_id"]]
    require(len(spawned) == 1, "Copilot evidence must corroborate exactly one agent start")
    position, spawn = spawned[0]
    data = spawn.get("data")
    require(isinstance(data, dict), "Copilot agent start lacks metadata")
    tool_call_id = data.get("toolCallId")
    require(isinstance(tool_call_id, str) and tool_call_id, "Copilot agent start lacks owning tool call")
    calls = [event for event in events[:position] if event.get("type") == "tool.execution_start" and event.get("data", {}).get("toolCallId") == tool_call_id]
    require(len(calls) == 1, "Copilot agent start must have exactly one preceding owning tool call")
    call = calls[0]
    require(call.get("agentId", session_id) == packet["parent_agent_id"], "Copilot evidence does not corroborate parent identity")
    arguments = call.get("data", {}).get("arguments", {})
    require(isinstance(arguments, dict), "Copilot owning tool arguments must be an object")
    prompt = arguments.get("prompt", "")
    require(isinstance(prompt, str) and marker(packet) in prompt, "Copilot task must corroborate exact request/candidate/stage/role")
    require(data.get("interactionId") == packet["task_id"], "Copilot evidence does not corroborate task identity")
    terminal = [event for index, event in enumerate(events) if index > position and event.get("agentId") == packet["agent_id"] and event.get("type") in ("subagent.completed", "subagent.failed", "subagent.cancelled")]
    require(len(terminal) <= 1, "Copilot evidence has conflicting terminal events")
    if packet["status"] == "running":
        require(not terminal, "Copilot evidence already records a terminal task")
    else:
        require(packet["status"] in ("completed", "failed", "cancelled") and len(terminal) == 1 and terminal[0]["type"] == "subagent." + packet["status"], "Copilot evidence does not corroborate terminal status")
        require(terminal[0].get("data", {}).get("toolCallId") == tool_call_id, "Copilot terminal event has wrong owning tool call")
    return {"spawn_tool_call_id": tool_call_id, "session_attestation": "Copilot session and owning task event identity checked; local journal supplied by host"}


def corroborate(path, packet):
    events = _read_events(path)
    if packet.get("source") == "copilot-native":
        return _corroborate_copilot(events, packet)
    require(packet.get("source") == "kimi-native", "unsupported native host evidence source")
    return _corroborate_kimi(events, packet)
