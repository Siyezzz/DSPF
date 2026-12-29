import copy
import shutil
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from runtime.common import QTError, atomic, load, relative, sha
from runtime.controller import Controller
from runtime.gates import observed
from runtime.numerical import produce
from scripts.demo import create


class ControllerTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.config = Path(create(self.root)["config"])
        value = load(self.config)
        value["policy"]["host_evidence"] = "constructed-test"
        atomic(self.config, value)
        self.time = datetime(2026, 1, 1, tzinfo=timezone.utc)
        package = self.root / "package"
        shutil.copytree(Path(__file__).resolve().parents[1], package, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        self.controller = Controller(self.root, package=package, clock=lambda: self.time)
        self.controller.initialize(self.config, "session-test", "main")
        self.counter = 0

    def packet(self, job, status="running", agent=None):
        state = self.controller.read()
        self.counter += 1
        parent = "main" if not job["parent_job_id"] else state["jobs"][job["parent_job_id"]]["attempts"][-1]["observation"]["agent_id"]
        value = {"schema_version": 1, "source": "constructed-test", "session_id": "session-test", "agent_id": agent or f"agent-{self.counter}", "task_id": None, "parent_agent_id": parent, "status": status}
        value.update({key: job[key] for key in ("role", "request_id", "candidate_id", "stage_id")})
        evidence = self.root / ".qt" / "host" / f"{self.counter}.json"
        atomic(evidence, {"schema_version": 1, "observation": value})
        return value | {"transcript": {"path": relative(self.root, evidence), "sha256": sha(evidence)}}

    def begin(self, job):
        packet = self.packet(job)
        result = self.controller.begin(self.controller.read()["state_revision"], job["job_id"], packet)
        return result["result"], packet

    def submit(self, job, started, payload=None):
        state = self.controller.read()
        job = state["jobs"][job["job_id"]]
        folder = self.root / job["output_prefix"]
        folder.mkdir(parents=True, exist_ok=True)
        evidence = folder / "analysis.json"
        atomic(evidence, {"summary": "Constructed controller test evidence"})
        if payload is None:
            if job["role"] == "qt-generator":
                resolutions = [{"id": item["id"], "resolution": "Repair disclosure included in the frozen report"} for item in state["open_findings"]]
                if not (folder / "bundle").exists():
                    produce(self.config, folder / "bundle", resolutions=resolutions)
                payload = {"bundle": relative(self.root, folder / "bundle"), "summary": "Numerically reproduced", "resolved_findings": resolutions}
            elif job["role"] in ("qt-data", "qt-features", "qt-backtest"):
                payload = {"summary": "Constructed evidence", "evidence": [relative(self.root, evidence)]}
            else:
                payload = {"summary": "Constructed full review", "verdict": "ACCEPT", "findings": []}
        result = {key: job[key] for key in ("request_id", "candidate_id", "role", "round", "stage_id")}
        result.update({"attempt_id": job["active_attempt"], "package_version": state["package_version"], "artifacts": [{"path": relative(self.root, evidence), "sha256": sha(evidence)}], "payload": payload})
        result_path = folder / "return.json"
        atomic(result_path, result)
        packet = self.packet(job, "completed", started["agent_id"])
        return self.controller.accept(state["state_revision"], job["job_id"], result_path, packet)

    def team(self, lead_payload=None):
        lead = self.controller.available(self.controller.read())[0]
        lead, packet = self.begin(lead)
        for child in self.controller.available(self.controller.read()):
            child, started = self.begin(child)
            self.submit(child, started)
        return self.submit(lead, packet, lead_payload)

    def test_full_nested_coverage_two_fresh_reviews_and_manifest(self):
        self.team()
        self.team()
        self.assertEqual(self.controller.read()["stage"], "review")
        self.team()
        state = self.controller.read()
        self.assertEqual(state["stage"], "delivery")
        self.assertEqual(len(state["host_agents"]), 14)
        self.controller.finalize(state["state_revision"])
        self.assertEqual(self.controller.verify()["host_evidence"], "constructed-test")
        with self.assertRaisesRegex(QTError, "terminal"):
            self.controller.control(self.controller.read()["state_revision"], "cancel")

    def test_repair_replaces_candidate_and_resets_review_coverage(self):
        self.team()
        state = self.controller.read()
        first = state["candidate_id"]
        finding = {"id": "sample-warning", "severity": "MAJOR", "artifact": next(iter(state["candidate"]["files"])), "detail": "Require explicit repair disclosure"}
        self.team({"summary": "Constructed repair request", "verdict": "REVISE", "findings": [finding]})
        self.assertNotEqual(self.controller.read()["candidate_id"], first)
        self.assertIsNone(self.controller.read()["candidate"])
        self.team()
        state = self.controller.read()
        self.assertEqual(state["candidate"]["resolutions"][0]["id"], finding["id"])
        self.assertTrue(state["candidate"]["resolutions"][0]["resolution"])
        self.assertEqual(state["open_findings"], [])
        self.team()
        self.assertNotEqual(self.controller.read()["stage"], "delivery")
        self.team()
        self.controller.finalize(self.controller.read()["state_revision"])
        self.assertTrue(self.controller.verify()["verified"])

    def test_host_bytes_must_corroborate_identity(self):
        state = self.controller.read()
        job = state["jobs"][state["current_jobs"][0]]
        packet = self.packet(job)
        packet["agent_id"] = "forged-agent"
        with self.assertRaisesRegex(QTError, "corroborate"):
            observed(self.root, state, job, packet, {"running"})

    def test_init_requires_exact_session_and_package(self):
        with self.assertRaisesRegex(QTError, "session"):
            self.controller.initialize(self.config, "other-session", "main")

    def test_recovery_preserves_completed_attempt_for_exact_return_acceptance(self):
        lead, lead_started = self.begin(self.controller.available(self.controller.read())[0])
        child, started = self.begin(self.controller.available(self.controller.read())[0])
        state = self.controller.read()
        completed = self.packet(state["jobs"][child["job_id"]], "completed", started["agent_id"])
        running = self.packet(state["jobs"][lead["job_id"]], "running", lead_started["agent_id"])
        recovered = self.controller.recover(state["state_revision"], [running, completed])
        job_state = recovered["state"]["jobs"][child["job_id"]]
        self.assertEqual(job_state["active_attempt"], child["active_attempt"])
        self.assertEqual(job_state["attempts"][-1]["recovery_observation"], completed)
        self.assertEqual(recovered["state"]["next_step"], "accept_completed_return")
        self.assertNotIn(child["job_id"], {item["job_id"] for item in self.controller.available(recovered["state"])})
        self.submit(child, started)
        self.assertEqual(self.controller.read()["jobs"][child["job_id"]]["status"], "accepted")

    def test_timeout_pause_trace_and_input_tamper(self):
        job = self.controller.available(self.controller.read())[0]
        self.begin(job)
        state = self.controller.read()
        self.time += timedelta(seconds=state["policy"]["max_task_wait_seconds"])
        self.controller.recover(state["state_revision"], [self.packet(state["jobs"][job["job_id"]], "running", state["host_agents"][0])])
        self.assertEqual(self.controller.read()["jobs"][job["job_id"]]["status"], "pending")
        revision = self.controller.read()["state_revision"]
        self.controller.control(revision, "pause")
        (self.root / ".qt" / "trace.jsonl").write_bytes(b"truncated")
        state = self.controller.read()
        self.controller.recover(state["state_revision"], [])
        self.assertNotEqual((self.root / ".qt" / "trace.jsonl").read_bytes(), b"truncated")
        self.config.write_bytes(self.config.read_bytes() + b" ")
        with self.assertRaisesRegex(QTError, "input bytes"):
            self.controller.control(self.controller.read()["state_revision"], "resume")

    def test_failed_freeze_can_retry_without_orphan(self):
        lead = self.controller.available(self.controller.read())[0]
        lead, started = self.begin(lead)
        for child in self.controller.available(self.controller.read()):
            child, packet = self.begin(child)
            self.submit(child, packet)
        original = self.controller.record_file
        def failing(state, path, kind):
            if kind == "specialist":
                raise QTError("injected acceptance failure")
            return original(state, path, kind)
        with patch.object(self.controller, "record_file", side_effect=failing):
            with self.assertRaisesRegex(QTError, "injected"):
                self.submit(lead, started)
        self.submit(lead, started)
        self.assertEqual(self.controller.read()["stage"], "review")
