import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from runtime.common import QTError, atomic_bytes, canonical
from runtime.host import corroborate, marker


class HostTests(unittest.TestCase):
    def test_copilot_start_and_terminal_corroboration(self):
        with TemporaryDirectory() as temp:
            path = Path(temp) / "events.jsonl"
            packet = {"session_id": "session", "agent_id": "child", "parent_agent_id": "main", "task_id": "interaction", "role": "qt-critic", "request_id": "request", "candidate_id": "candidate", "stage_id": "stage", "status": "running", "source": "copilot-native"}
            start = {"type": "subagent.started", "id": "start", "parentId": "parent", "agentId": "child", "data": {"toolCallId": "call", "agentName": "qt-critic", "agentDescription": marker(packet), "interactionId": "interaction"}}
            parent = {"type": "tool.execution_start", "id": "parent", "parentId": "root", "agentId": "main", "data": {}}
            tool = {"type": "tool.execution_start", "id": "tool", "parentId": "parent", "agentId": "main", "data": {"toolCallId": "call", "arguments": {"prompt": marker(packet)}}}
            root = {"type": "session.start", "id": "root", "data": {"sessionId": "session"}}
            atomic_bytes(path, b"".join(canonical(item) for item in (root, parent, tool, start)))
            self.assertEqual(corroborate(path, packet)["spawn_tool_call_id"], "call")
            packet["status"] = "completed"
            terminal = {"type": "subagent.completed", "agentId": "child", "data": {"toolCallId": "call"}}
            atomic_bytes(path, b"".join(canonical(item) for item in (root, parent, tool, start, terminal)))
            corroborate(path, packet)
            for key, value in (("parent_agent_id", "forged"), ("session_id", "forged"), ("role", "qt-data"), ("task_id", None)):
                with self.subTest(key=key), self.assertRaises(QTError):
                    corroborate(path, packet | {key: value})
            tool.pop("agentId")
            atomic_bytes(path, b"".join(canonical(item) for item in (root, tool, start, terminal)))
            corroborate(path, packet | {"parent_agent_id": "session"})
            with self.assertRaises(QTError):
                corroborate(path, packet)
            terminal["data"]["toolCallId"] = "forged"
            atomic_bytes(path, b"".join(canonical(item) for item in (root, tool, start, terminal)))
            with self.assertRaises(QTError):
                corroborate(path, packet | {"parent_agent_id": "session"})

    def test_native_spawn_and_terminal_corroboration(self):
        with TemporaryDirectory() as temp:
            path = Path(temp) / "wire.jsonl"
            packet = {"agent_id": "child", "parent_agent_id": "main", "task_id": None, "role": "qt-critic", "request_id": "request", "candidate_id": "candidate", "stage_id": "stage", "status": "running", "source": "kimi-native"}
            spawn = {"type": "subagent.spawned", "subagentId": "child", "parentAgentId": "main", "parentToolCallId": "call", "subagentName": "qt-critic", "description": marker(packet)}
            atomic_bytes(path, canonical(spawn))
            self.assertEqual(corroborate(path, packet)["spawn_tool_call_id"], "call")
            packet["status"] = "completed"
            with self.assertRaisesRegex(QTError, "terminal"):
                corroborate(path, packet)
            atomic_bytes(path, canonical(spawn) + canonical({"type": "subagent.completed", "subagentId": "child"}))
            corroborate(path, packet)
            for key, value in (("parent_agent_id", "forged"), ("task_id", "forged"), ("request_id", "stale"), ("role", "qt-generator")):
                with self.subTest(key=key):
                    with self.assertRaises(QTError):
                        corroborate(path, packet | {key: value})
            with self.assertRaisesRegex(QTError, "terminal task"):
                corroborate(path, packet | {"status": "running"})
            atomic_bytes(path, canonical(spawn) + canonical(spawn))
            with self.assertRaisesRegex(QTError, "exactly one"):
                corroborate(path, packet)
