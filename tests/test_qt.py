import copy
import csv
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import qt_runtime
import tiltwise
import verify_delivery


class QTRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.clock = datetime(2026, 12, 24, tzinfo=timezone.utc)
        clock = patch.object(qt_runtime, "now", side_effect=lambda: self.clock)
        runs = patch.object(tiltwise, "RUNS", self.root / "runs")
        for replacement in (clock, runs):
            replacement.start()
            self.addCleanup(replacement.stop)
        self.policy = {"task_wait_seconds": 10, "total_elapsed_seconds": 100, "maximum_task_attempts": 2}
        source = Path(__file__).resolve().parent / "fixtures" / "portfolios.csv"
        (self.root / "input.csv").write_bytes(source.read_bytes())
        with source.open(encoding="utf-8", newline="") as stream:
            columns = next(csv.reader(stream))[1:]
        self.request = {
            "source": "input.csv", "month": "2020-02", "units": "percent",
            "source_label": "Constructed QT controller fixture", "source_url": "https://example.invalid/synthetic",
            "retrieved_at": "2020-03-01", "horizons": [1, 3, 12], "scenarios": [],
            "portfolio": dict(zip(columns, ("1", "0", "0", "0", "0", "0"))),
            "benchmark": dict(zip(columns, ("0", "1", "0", "0", "0", "0"))),
        }
        tiltwise.atomic(self.root / "request.json", self.request)
        self.result = tiltwise.intake(self.root / "request.json", self.policy)
        self.path = Path(self.result["run_dir"])

    def begin(self):
        tiltwise.next_job(self.path)
        return tiltwise.qt_attempt(self.path, tiltwise.status(self.path)["revision"])

    def receipt(self, attempt, output):
        job = attempt["job"]
        return {key: job[key] for key in ("run_id", "job_id", "role", "evidence_sha256", "candidate_sha256")} | {
            "host": {"workflow_run_id": "constructed-test-not-model-execution", "agent_label": attempt["attempt"]["dispatch_label"]},
            "attempt_id": attempt["attempt"]["attempt_id"],
            "expected_revision": attempt["attempt"]["expected_revision"], "output": output,
        }

    def analysis(self):
        return {"summary": "Compare allocations.", "focus_metrics": ["portfolio.monthly_return"], "limitations": ["Synthetic fixture."]}

    def complete(self):
        tiltwise.accept(self.path, self.receipt(self.begin(), self.analysis()))
        evidence = tiltwise.load(self.path / "evidence.json")
        candidate = {
            "title": "Constructed test brief", "summary": "Compare the supplied allocations.",
            "claims": [{"metric_id": key, "value": evidence["metrics"][key]["value"], "interpretation": "Calculated comparison."} for key in tiltwise.required_claim_ids(evidence)],
            "risks": ["Synthetic fixture, not investment evidence."], "meeting_questions": ["Are the assumptions appropriate?"],
        }
        tiltwise.accept(self.path, self.receipt(self.begin(), candidate))
        for _ in range(4):
            tiltwise.accept(self.path, self.receipt(self.begin(), {"verdict": "pass", "findings": []}))
        tiltwise.release(self.path, "Constructed test owner")

    def test_attempt_revision_timeout_quarantine_and_budget(self):
        first = self.begin()
        active = tiltwise.status(self.path)
        self.assertEqual(tiltwise.qt_attempt(self.path, active["revision"]), first)
        with self.assertRaisesRegex(ValueError, "revision"):
            tiltwise.qt_attempt(self.path, active["revision"] - 1)
        self.clock += timedelta(seconds=10)
        self.assertIsNone(tiltwise.status(self.path)["qt"]["active_attempt"])
        second = self.begin()
        before = (self.path / "state.json").read_bytes()
        with self.assertRaisesRegex(ValueError, "current active attempt"):
            tiltwise.accept(self.path, self.receipt(first, self.analysis()))
        self.assertEqual((self.path / "state.json").read_bytes(), before)
        self.assertEqual(len(list((self.path / "quarantine").glob("*.json"))), 1)
        result = tiltwise.qt_attempt(self.path, second["attempt"]["expected_revision"], {"attempt_id": second["attempt"]["attempt_id"], "reason": "Observed provider error"})
        self.assertEqual(result["state"], "blocked")
        self.assertIsNone(tiltwise.next_job(self.path)["job"])

    def test_pause_counts_elapsed_cancel_is_terminal_and_repeat_is_idempotent(self):
        tiltwise.next_job(self.path)
        tiltwise.pause_resume(self.path, True)
        tiltwise.pause_resume(self.path, False)
        attempt = self.begin()
        with self.assertRaisesRegex(ValueError, "safe boundary"):
            tiltwise.pause_resume(self.path, True)
        receipt = self.receipt(attempt, self.analysis())
        tiltwise.accept(self.path, receipt)
        before = (self.path / "state.json").read_bytes()
        self.assertTrue(tiltwise.accept(self.path, receipt)["idempotent"])
        self.assertEqual((self.path / "state.json").read_bytes(), before)
        with self.assertRaisesRegex(ValueError, "conflicting return"):
            tiltwise.accept(self.path, receipt | {"output": {}})
        self.assertEqual((self.path / "state.json").read_bytes(), before)
        self.assertEqual(len(list((self.path / "quarantine").glob("*.json"))), 1)
        tiltwise.cancel(self.path, "Owner stopped this run")
        self.assertTrue(tiltwise.cancel(self.path, "Same terminal request")["idempotent"])
        with self.assertRaisesRegex(ValueError, "requires paused"):
            tiltwise.pause_resume(self.path, False)
        self.assertIsNone(tiltwise.next_job(self.path)["job"])
        later = self.request | {"source_label": "Separate elapsed fixture"}
        tiltwise.atomic(self.root / "later.json", later)
        self.path = Path(tiltwise.intake(self.root / "later.json", self.policy)["run_dir"])
        tiltwise.pause_resume(self.path, True)
        self.clock += timedelta(seconds=100)
        self.assertEqual(tiltwise.status(self.path)["qt"]["stop_reason"], "total_elapsed_exhausted")

    def test_release_export_update_deduplication_and_parent_immutability(self):
        self.complete()
        parent_bytes = (self.path / "state.json").read_bytes()
        export = self.root / "export"
        tiltwise.export(self.path, export)
        self.assertEqual(verify_delivery.verify(export)["accepted_agent_returns"], 6)
        duplicate = tiltwise.intake(self.root / "request.json", self.policy, self.path)
        self.assertEqual(duplicate["run_id"], self.path.name)
        policy_update = tiltwise.intake(self.root / "request.json", self.policy | {"maximum_task_attempts": 3}, self.path)
        self.assertNotEqual(policy_update["run_id"], self.path.name)
        changed = copy.deepcopy(self.request)
        changed["month"] = "2020-01"
        tiltwise.atomic(self.root / "update.json", changed)
        first = tiltwise.intake(self.root / "update.json", self.policy, self.path)
        second = tiltwise.intake(self.root / "update.json", self.policy, self.path)
        self.assertEqual(first["run_id"], second["run_id"])
        self.assertTrue(second["deduplicated"])
        self.assertEqual(tiltwise.status(Path(first["run_dir"]))["qt"]["parent_run_id"], self.path.name)
        self.assertEqual((self.path / "state.json").read_bytes(), parent_bytes)

    def test_interrupted_attempt_state_write_reuses_the_exact_attempt(self):
        tiltwise.next_job(self.path)
        revision = tiltwise.status(self.path)["revision"]
        before = (self.path / "state.json").read_bytes()
        with patch.object(tiltwise.os, "replace", side_effect=OSError("interrupted QT attempt")):
            with self.assertRaisesRegex(OSError, "interrupted QT"):
                tiltwise.qt_attempt(self.path, revision)
        self.assertEqual((self.path / "state.json").read_bytes(), before)
        attempt = tiltwise.qt_attempt(self.path, revision)
        self.assertEqual(attempt["attempt"]["number"], 1)
        tiltwise.accept(self.path, self.receipt(attempt, self.analysis()))

    def test_host_attempt_ownership_prevents_competing_dispatch_and_wrong_provenance(self):
        tiltwise.next_job(self.path)
        attempt = tiltwise.qt_attempt(self.path, tiltwise.status(self.path)["revision"], workflow_run_id="constructed-owner-workflow")
        revision = attempt["attempt"]["expected_revision"]
        before = (self.path / "state.json").read_bytes()
        with self.assertRaisesRegex(ValueError, "another host workflow"):
            tiltwise.qt_attempt(self.path, revision, workflow_run_id="constructed-competing-workflow")
        receipt = self.receipt(attempt, self.analysis())
        with self.assertRaisesRegex(ValueError, "provenance"):
            tiltwise.accept(self.path, receipt)
        self.assertEqual((self.path / "state.json").read_bytes(), before)
        receipt["host"]["workflow_run_id"] = "constructed-owner-workflow"
        with self.assertRaisesRegex(ValueError, "output requires"):
            tiltwise.accept(self.path, receipt | {"output": {}})
        self.assertEqual((self.path / "state.json").read_bytes(), before)
        quarantined = list((self.path / "quarantine").glob("*.json"))
        self.assertEqual(len(quarantined), 2)
        self.assertTrue(any(tiltwise.load(item)["receipt"]["output"] == {} for item in quarantined))
        tiltwise.accept(self.path, receipt)


if __name__ == "__main__":
    unittest.main()
