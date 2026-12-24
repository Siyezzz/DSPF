import csv
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import qt_evolution as evo
import tiltwise as tw


class QTEvolutionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name) / "baseline"
        self.proposal = Path(temporary.name) / "candidate"
        for name in tw.operating_version():
            for root in (self.root, self.proposal):
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((tw.ROOT / name).read_bytes())
        self.skill = ".github/skills/evidence-integrity/SKILL.md"
        with (self.proposal / self.skill).open("a", encoding="utf-8") as stream:
            stream.write("\nState the observation month in the analysis summary.\n")
        source = Path(__file__).resolve().parent / "fixtures" / "portfolios.csv"
        (self.root / "input.csv").write_bytes(source.read_bytes())
        with source.open(encoding="utf-8", newline="") as stream:
            reader = csv.reader(stream)
            columns = next(reader)[1:]
            available = [row[0][:7] for row in reader]
            months = [available[0], available[-1], available[-1]]
        for replacement in (patch.object(tw, "ROOT", self.root), patch.object(tw, "RUNS", self.root / ".tiltwise" / "runs")):
            replacement.start()
            self.addCleanup(replacement.stop)
        self.runs = []
        for index, month in enumerate(months):
            weights = ("0.5", "0.5", "0", "0", "0", "0") if index == 2 else ("1", "0", "0", "0", "0", "0")
            request = {"source": "input.csv", "month": month, "units": "percent", "source_label": "Constructed Evo fixture", "source_url": "https://example.invalid/synthetic", "retrieved_at": "2020-03-01", "horizons": [1, 3, 12], "scenarios": [], "portfolio": dict(zip(columns, weights)), "benchmark": dict(zip(columns, ("0", "1", "0", "0", "0", "0")))}
            tw.atomic(self.root / "request.json", request)
            self.runs.append(Path(tw.intake(self.root / "request.json")["run_dir"]))
        self.plan = {"issue": "Constructed test of missing analysis fields", "hypothesis": "Explicit month instruction may improve completeness", "change": "One evidence-integrity instruction", "proposal_root": str(self.proposal), "proposer_context_id": "constructed-proposer-not-model", "rollback_condition": "Any regression on subsequent research", "signals": [{"run_dir": str(self.runs[0]), "observation": "Constructed controller test, not empirical model evidence"}], "cases": [{"case_id": split, "split": split, "run_dir": str(run), "role": "analyst"} for split, run in zip(("development", "reserved", "regression"), self.runs)], "criteria": {"minimum_improved_cases": 1, "maximum_elapsed_ratio": 2}, "conditions": {"model_policy": "same-host-default", "task_wait_seconds": 60}}
        self.plan_file = self.root / "plan.json"
        tw.atomic(self.plan_file, self.plan)

    def capture(self):
        result = evo.capture(self.plan_file)
        self.path = Path(result["evolution_dir"])
        return result

    def receipt(self, case_id, side, good=True):
        job = evo.job(self.path, case_id, side)
        output = {"summary": "Constructed analysis result", "focus_metrics": ["portfolio.monthly_return"], "limitations": ["Fixture, not actual model execution"]} if good else {}
        return {"case_id": case_id, "side": side, "conditions_sha256": job["conditions_sha256"], "output": output, "error": "", "elapsed_seconds": 1, "host": {"workflow_run_id": "constructed-comparison-not-model", "agent_label": job["job_id"]}}

    def evaluate(self, regression=False):
        for case_id in ("development", "reserved", "regression"):
            evo.record(self.path, self.receipt(case_id, "baseline", case_id != "development"))
            evo.record(self.path, self.receipt(case_id, "candidate", not regression or case_id != "regression"))
        job = evo.review_job(self.path)
        return {"host": {"workflow_run_id": "constructed-review-not-model", "agent_label": job["job_id"]}, "output": {"recommendation": "adopt", "findings": [], "limitations": ["Constructed returns verify gates, not improved model behavior"]}}

    def test_frozen_matched_jobs_adoption_old_run_guard_and_verified_rollback(self):
        external = self.root.parent / "external-research" / ".tiltwise" / "runs" / self.runs[0].name
        shutil.copytree(self.runs[0], external)
        self.plan["signals"][0]["run_dir"] = str(external)
        self.plan["cases"][0]["run_dir"] = str(external)
        tw.atomic(self.plan_file, self.plan)
        initial = self.capture()
        self.assertEqual(tw.load(self.path / "signals.json")[0]["run_dir"], str(external))
        self.assertEqual((self.path / "signals" / "0" / "state.json").read_bytes(), (external / "state.json").read_bytes())
        evo.bind(self.path, "constructed-comparison-not-model")
        before = (self.path / "state.json").read_bytes()
        with self.assertRaisesRegex(ValueError, "another native workflow"):
            evo.bind(self.path, "constructed-competing-workflow")
        self.assertEqual((self.path / "state.json").read_bytes(), before)
        baseline = evo.job(self.path, "development", "baseline")
        candidate = evo.job(self.path, "development", "candidate")
        self.assertNotIn("State the observation month", baseline["prompt"])
        self.assertIn("State the observation month", candidate["prompt"])
        with self.assertRaisesRegex(ValueError, "all baseline"):
            evo.review_job(self.path)
        review = self.evaluate()
        self.assertTrue(evo.status(self.path)["comparison"]["eligible"])
        self.assertIn('"outcomes"', evo.review_job(self.path)["prompt"])
        evo.review(self.path, review)
        original = (self.root / self.skill).read_bytes()
        evo.decide(self.path, "adopt", "Constructed owner", "Exercise evaluated adoption gate")
        self.assertEqual(tw.digest(tw.operating_version()), initial["candidate_id"])
        with self.assertRaisesRegex(ValueError, "operating code"):
            tw.next_job(self.runs[0])
        new = tw.intake(self.root / "request.json")
        self.assertNotIn(Path(new["run_dir"]), self.runs)
        evo.decide(self.path, "rollback", "Constructed owner", "Exercise verified rollback")
        self.assertEqual((self.root / self.skill).read_bytes(), original)
        self.assertEqual(tw.digest(tw.operating_version()), initial["baseline_id"])
        self.assertIsNotNone(tw.next_job(self.runs[0])["job"])
        self.assertEqual(evo.status(self.path)["status"], "rolled_back")

    def test_conditions_conflicts_regression_and_retention(self):
        self.capture()
        receipt = self.receipt("development", "baseline", False)
        with self.assertRaisesRegex(ValueError, "conditions"):
            evo.record(self.path, receipt | {"conditions_sha256": "wrong"})
        before = (self.path / "state.json").read_bytes()
        with patch.object(tw, "save_state", side_effect=OSError("constructed collection interruption")):
            with self.assertRaisesRegex(OSError, "collection interruption"):
                evo.record(self.path, receipt)
        self.assertEqual((self.path / "state.json").read_bytes(), before)
        with self.assertRaisesRegex(ValueError, "saved comparison return differs"):
            evo.record(self.path, receipt | {"elapsed_seconds": 2})
        evo.record(self.path, receipt)
        self.assertTrue(evo.record(self.path, receipt)["idempotent"])
        with self.assertRaisesRegex(ValueError, "quarantined"):
            evo.record(self.path, receipt | {"elapsed_seconds": 2})
        review = self.evaluate(regression=True)
        evo.review(self.path, review)
        with self.assertRaisesRegex(ValueError, "eligible comparison"):
            evo.decide(self.path, "adopt", "Constructed owner", "Must be rejected")
        before = tw.operating_version()
        self.assertEqual(evo.decide(self.path, "retain", "Constructed owner", "Observed regression")["status"], "retained")
        self.assertEqual(tw.operating_version(), before)

    def test_duplicate_evidence_reserved_reuse_and_tamper_are_rejected(self):
        executable = self.proposal / "src" / "qt_runtime.py"
        original = executable.read_bytes()
        executable.write_bytes(original + b"\n")
        with self.assertRaisesRegex(ValueError, "instruction and role changes only"):
            evo.capture(self.plan_file)
        executable.write_bytes(original)
        plan = json.loads(json.dumps(self.plan))
        plan["cases"][1]["run_dir"] = plan["cases"][0]["run_dir"]
        tw.atomic(self.plan_file, plan)
        with self.assertRaisesRegex(ValueError, "duplicated"):
            evo.capture(self.plan_file)
        changed_request = tw.load(self.runs[0] / "request.json") | {"source": "input.csv", "title": "Different title for identical underlying evidence", "customer": "Another label"}
        tw.atomic(self.root / "relabeled.json", changed_request)
        relabeled = tw.intake(self.root / "relabeled.json")
        plan["cases"][1]["run_dir"] = relabeled["run_dir"]
        tw.atomic(self.plan_file, plan)
        with self.assertRaisesRegex(ValueError, "duplicated"):
            evo.capture(self.plan_file)
        tw.atomic(self.plan_file, self.plan)
        first = self.capture()
        self.assertTrue(evo.capture(self.plan_file)["deduplicated"])
        tw.atomic(self.plan_file, self.plan | {"hypothesis": "Another proposal after viewing reserved cases"})
        with self.assertRaisesRegex(ValueError, "earlier preregistered"):
            evo.capture(self.plan_file)
        frozen = evo.home() / "packages" / first["candidate_id"] / self.skill
        frozen.write_bytes(frozen.read_bytes() + b"\nchanged")
        with self.assertRaisesRegex(ValueError, "integrity mismatch"):
            evo.status(self.path)

    def test_interrupted_install_blocks_intake_and_rollback_recovers(self):
        self.capture()
        evo.review(self.path, self.evaluate())
        replace = evo.os.replace

        def interrupted(source, destination):
            if str(source).endswith(".qt-install"):
                raise OSError("constructed installation interruption")
            return replace(source, destination)

        with patch.object(evo.os, "replace", side_effect=interrupted):
            with self.assertRaisesRegex(OSError, "installation interruption"):
                evo.decide(self.path, "adopt", "Constructed owner", "Exercise interrupted installation")
        with self.assertRaisesRegex(ValueError, "interrupted"):
            tw.intake(self.root / "request.json")
        self.assertEqual(evo.decide(self.path, "rollback", "Constructed owner", "Recover incomplete installation")["status"], "rolled_back")
        self.assertFalse((evo.home() / "install.pending.json").exists())
        self.assertIsNotNone(tw.next_job(self.runs[0])["job"])
        state = tw.load(self.path / "state.json")
        state["status"] = "installing"
        tw.atomic(self.path / "state.json", state)
        self.assertEqual(evo.decide(self.path, "rollback", "Constructed owner", "Recover before installation marker")["status"], "rolled_back")


if __name__ == "__main__":
    unittest.main()
