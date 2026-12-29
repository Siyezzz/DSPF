import json

from .common import QTError, require


def marker(packet):
    return "QT/" + "/".join(packet[key] for key in ("request_id", "candidate_id", "stage_id", "role"))


def corroborate(path, packet):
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
