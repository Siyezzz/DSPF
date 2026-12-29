import json
import shutil
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from runtime.common import atomic, package_identity
from runtime.evolution import Evolution


class EvolutionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.package = self.root / "package"
        self.proposal = self.root / "proposal"
        self.home = self.root / "home"
        for package in (self.package, self.proposal):
            (package / "runtime").mkdir(parents=True)
            (package / "scripts").mkdir()
            (package / "references").mkdir()
            (package / "kimi.plugin.json").write_text('{"name":"qt","version":"1.2.3"}', encoding="utf-8")
            (package / "runtime" / "controller.py").write_text("pass\n", encoding="utf-8")
            (package / "scripts" / "qt.py").write_text("pass\n", encoding="utf-8")
            (package / "references" / "evolution.md").write_text("Analyze the case.", encoding="utf-8")
        (self.proposal / "references" / "evolution.md").write_text("Analyze the case and report limitations.", encoding="utf-8")
        self.project = self.root / "project" / ".qt" / "runs" / "run-a"
        self.project.mkdir(parents=True)
        atomic(self.project / "state.json", {"project_id": "project-a", "run_id": "run-a", "package_version": {"version": "1.2.3", "sha256": "x"}, "state_revision": 4, "inputs": {}, "verified_artifacts": {}})
        (self.project / "trace.jsonl").write_text("{}\n", encoding="utf-8")
        self.real_project = self.root / "real-project"
        real_run = self.real_project / ".qt" / "runs" / "actual-run"
        real_run.mkdir(parents=True)
        atomic(self.real_project / ".qt" / "state.json", {"project_id": "real-project", "run_id": "actual-run", "package_version": {"version": "1.2.3", "sha256": "x"}, "state_revision": 8, "inputs": {}, "verified_artifacts": {".qt/runs/actual-run/delivery-manifest.json": {"sha256": "pending", "kind": "manifest"}}})
        artifact_path = real_run / "delivery-manifest.json"
        artifact_path.write_text("verified", encoding="utf-8")
        from runtime.common import sha
        real_state = json.loads((self.real_project / ".qt" / "state.json").read_text(encoding="utf-8"))
        real_state["verified_artifacts"][".qt/runs/actual-run/delivery-manifest.json"]["sha256"] = sha(artifact_path)
        atomic(self.real_project / ".qt" / "state.json", real_state)
        (real_run / "trace.jsonl").write_text("{}\n", encoding="utf-8")
        second = self.root / "project" / ".qt" / "runs" / "run-b"
        shutil.copytree(self.project, second)
        state = json.loads((second / "state.json").read_text(encoding="utf-8"))
        state["run_id"] = "run-b"
        atomic(second / "state.json", state)
        third = self.root / "other" / ".qt" / "runs" / "run-c"
        third.parent.mkdir(parents=True)
        shutil.copytree(self.project, third)
        state = json.loads((third / "state.json").read_text(encoding="utf-8"))
        state["run_id"] = "run-c"
        atomic(third / "state.json", state)
        self.plan = {"issue": "Missing observed limitation", "hypothesis": "Instruction improves completeness", "change": "Add one instruction", "proposal_root": str(self.proposal), "proposer_context_id": "test", "rollback_condition": "Any regression", "signals": [], "cases": [{"case_id": split, "split": split, "run_dir": str(path), "role": "analyst"} for split, path in zip(("development", "reserved", "regression"), (self.project, second, self.real_project / ".qt" / "runs"))], "criteria": {"minimum_improved_cases": 1, "maximum_elapsed_ratio": 2}, "conditions": {"model_policy": "same-host-default", "task_wait_seconds": 30}}
        self.plan_path = self.root / "plan.json"
        atomic(self.plan_path, self.plan)
        self.engine = Evolution(self.home, self.package)

    def capture(self):
        result = self.engine.capture(self.plan_path)
        return Path(result["evolution_dir"]), result

    def test_capture_receipts_review_and_default_retention(self):
        directory, result = self.capture()
        self.assertFalse(result["deduplicated"])
        self.assertTrue(self.engine.capture(self.plan_path)["deduplicated"])
        self.engine.bind(directory, "host-run")
        with self.assertRaisesRegex(ValueError, "another native workflow"):
            self.engine.bind(directory, "other-run")
        self.assertFalse(self.engine.status(directory)["comparison"]["eligible"])
        with self.assertRaisesRegex(ValueError, "host.corroborate"):
            self.engine.record(directory, {"case_id": "development", "side": "baseline", "conditions_sha256": "0" * 64, "output": {}, "error": "", "elapsed_seconds": 1, "host": {"workflow_run_id": "constructed-test", "agent_label": "forged"}})
        with self.assertRaisesRegex(ValueError, "independent review"):
            self.engine.review(directory, {})
        result = self.engine.decision(directory, "retain", "Test owner", "Keep current package")
        self.assertEqual(result["status"], "retained")
        self.assertEqual(package_identity(self.package)["version"], "1.2.3")

    def test_preregistered_split_forgery_and_active_lock_are_rejected(self):
        self.plan["cases"][1]["split"] = "development"
        atomic(self.plan_path, self.plan)
        with self.assertRaisesRegex(ValueError, "preregistered splits"):
            self.engine.capture(self.plan_path)
        self.plan["cases"][1]["split"] = "reserved"
        atomic(self.plan_path, self.plan)
        lock = self.project.parents[1] / "controller.lock"
        lock.write_text("locked", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "controller lock"):
            self.engine.capture(self.plan_path)

    def test_receipt_shaped_data_cannot_be_recorded_as_host_evidence(self):
        directory, result = self.capture()
        receipt = {"case_id": "development", "side": "baseline", "conditions_sha256": "0" * 64, "output": {}, "error": "", "elapsed_seconds": 1, "host": {"workflow_run_id": "constructed-test", "agent_label": "forged"}}
        with self.assertRaisesRegex(ValueError, "host.corroborate"):
            self.engine.record(directory, receipt)

    def test_owner_rejection_and_disabled_install_routes(self):
        directory, result = self.capture()
        for choice in ("adopt", "rollback"):
            with self.assertRaisesRegex(ValueError, "disabled"):
                self.engine.decide(directory, choice, "Test owner", "Reject unsupported install", "1.2.3")
        with self.assertRaisesRegex(ValueError, "disabled"):
            self.engine.repair_install("restore-old", "Test owner", "No transaction to repair")
        retained = self.engine.decide(directory, "retain", "Test owner", "Keep current package")
        self.assertEqual(retained["status"], "retained")
        self.assertEqual(package_identity(self.package)["version"], "1.2.3")

    def test_reserved_case_results_are_frozen_after_preregistration(self):
        directory, result = self.capture()
        self.engine.job(directory, "reserved", "baseline")
        self.plan["hypothesis"] = "Changed after reserved case access"
        atomic(self.plan_path, self.plan)
        with self.assertRaisesRegex(ValueError, "earlier preregistered"):
            self.engine.capture(self.plan_path)

    def test_explicit_lock_and_integrity_checks(self):
        lock = self.project.parents[1] / "controller.lock"
        lock.write_text("locked", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "controller lock"):
            self.engine.capture(self.plan_path)
        lock.unlink()
        directory, result = self.capture()
        frozen = self.home / ".qt" / "evo" / "packages" / result["candidate_id"] / "references" / "evolution.md"
        frozen.write_text("changed", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "integrity mismatch"):
            self.engine.status(directory)


if __name__ == "__main__":
    unittest.main()
