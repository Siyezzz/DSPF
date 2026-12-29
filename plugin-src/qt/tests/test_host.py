import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from runtime.common import QTError, atomic_bytes, canonical
from runtime.host import corroborate, marker


class HostTests(unittest.TestCase):
    def test_native_spawn_and_terminal_corroboration(self):
        with TemporaryDirectory() as temp:
            path = Path(temp) / "wire.jsonl"
            packet = {"agent_id": "child", "parent_agent_id": "main", "task_id": None, "role": "qt-critic", "request_id": "request", "candidate_id": "candidate", "stage_id": "stage", "status": "running"}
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
