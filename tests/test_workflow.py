import copy
import csv
import hashlib
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import tiltwise
import verify_delivery


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        version = patch.object(tiltwise, "operating_version", return_value={"unit-test": "fixed"})
        version.start()
        self.addCleanup(version.stop)
        self.path = self.root / ("a" * 24)
        self.path.mkdir()
        source = b"unchanged input\n"
        (self.path / "source.csv").write_bytes(source)
        self.evidence = {
            "month": "2026-10", "units": "percent",
            "source": {"sha256": hashlib.sha256(source).hexdigest(), "label": "Unit-test input", "url": "https://example.invalid"},
            "metrics": {
                "portfolio.monthly_return": {"value": "2.5", "unit": "%", "label": "Portfolio return"},
                "benchmark.monthly_return": {"value": "1.0", "unit": "%", "label": "Benchmark return"},
                "active.monthly_return": {"value": "1.5", "unit": "pp", "label": "Active return"},
            }, "limitations": ["Unit-test evidence only"],
        }
        self.request = {"month": "2026-10"}
        tiltwise.atomic(self.path / "request.json", self.request)
        tiltwise.atomic(self.path / "evidence.json", self.evidence)
        self.state = {
            "schema_version": "1.0", "run_id": self.path.name, "status": "working", "revision": 0,
            "created_at": tiltwise.stamp(), "updated_at": tiltwise.stamp(), "stage": "analyst",
            "candidate_version": 0, "candidate_sha256": "", "candidate_file": "", "review_round": 1,
            "evidence_sha256": tiltwise.digest(self.evidence), "request_sha256": tiltwise.digest(self.request),
            "operating_version": tiltwise.operating_version(),
            "pending": None, "receipts": {}, "reviews": [], "events": [], "feedback": [],
        }
        tiltwise.atomic(self.path / "state.json", self.state)

    def receipt(self, output):
        job = tiltwise.next_job(self.path)["job"]
        return {key: job[key] for key in ("run_id", "job_id", "role", "evidence_sha256", "candidate_sha256")} | {
            "host": {"workflow_run_id": "unit-test-not-an-agent-run", "agent_label": job["job_id"]}, "output": output,
        }

    def analysis(self):
        return {"summary": "Review the portfolio against its reference.", "focus_metrics": ["portfolio.monthly_return"], "limitations": ["Historical evidence only."]}

    def candidate(self, metric_ids=None):
        metrics = self.evidence["metrics"]
        if metric_ids is not None:
            metrics = {key: metrics[key] for key in metric_ids}
        return {
            "title": "Portfolio review", "summary": "Portfolio performance exceeded the reference.",
            "claims": [{"metric_id": key, "value": value["value"], "interpretation": "Observed monthly comparison."} for key, value in metrics.items()],
            "risks": ["Historical returns do not predict future performance."], "meeting_questions": ["Does the allocation still fit the mandate?"],
        }

    def calculated_evidence(self, units="percent", month="2020-02", scenario_count=1):
        source = Path(__file__).resolve().parent / "fixtures" / "portfolios.csv"
        with source.open(encoding="utf-8", newline="") as stream:
            columns = next(csv.reader(stream))[1:]
        (self.path / "source.csv").write_bytes(source.read_bytes())
        self.request = {
            "month": month, "units": units, "source_label": "Synthetic arithmetic fixture",
            "source_url": "https://example.invalid/synthetic", "retrieved_at": "2020-03-01",
            "portfolio": dict(zip(columns, ("0.1", "0.1", "0.2", "0.3", "0.15", "0.15"))),
            "benchmark": dict(zip(columns, ("0.1", "0.1", "0.1", "0.3", "0.2", "0.2"))),
            "horizons": [1, 3, 12],
            "scenarios": [
                {"name": f"Stress-{index}", "shocks": dict.fromkeys(columns, "-5")}
                for index in range(scenario_count)
            ],
        }
        self.evidence = tiltwise.analyze(self.request, self.path / "source.csv")
        self.state["evidence_sha256"] = tiltwise.digest(self.evidence)
        self.state["request_sha256"] = tiltwise.digest(self.request)
        tiltwise.atomic(self.path / "request.json", self.request)
        tiltwise.atomic(self.path / "evidence.json", self.evidence)
        tiltwise.atomic(self.path / "state.json", self.state)
        expected = [
            "horizon.1.portfolio", "horizon.1.benchmark", "horizon.1.active",
            "portfolio.max_drawdown", "benchmark.max_drawdown",
            "portfolio.annualized_volatility", "benchmark.annualized_volatility",
        ]
        expected += [
            f"scenario.stress-{index}.{role}"
            for index in range(scenario_count) for role in ("portfolio", "benchmark", "active")
        ]
        return sorted(key for key in expected if key in self.evidence["metrics"])

    def prepare_candidate(self):
        tiltwise.accept(self.path, self.receipt(self.analysis()))
        tiltwise.accept(self.path, self.receipt(self.candidate()))

    def test_dispatched_analyst_focus_bounds_match_acceptance(self):
        job = tiltwise.next_job(self.path)["job"]
        bounds = job["schema"]["properties"]["focus_metrics"]
        self.assertEqual((bounds.get("minItems"), bounds.get("maxItems")), (1, 30))
        for count in (0, 1, 30, 31):
            output = self.analysis()
            output["focus_metrics"] *= count
            with self.subTest(count=count):
                if 1 <= count <= 30:
                    self.assertEqual(tiltwise.validate_output("analyst", output, self.evidence), output)
                else:
                    with self.assertRaisesRegex(ValueError, "focus_metrics"):
                        tiltwise.validate_output("analyst", output, self.evidence)

    def test_writer_omissions_preserve_pending_job_and_state(self):
        required = self.calculated_evidence()
        tiltwise.accept(self.path, self.receipt(self.analysis()))
        receipt = self.receipt(self.candidate(required))
        before = (self.path / "state.json").read_bytes()
        for missing in ("horizon.1.benchmark", "portfolio.annualized_volatility", "scenario.stress-0.active"):
            rejected = copy.deepcopy(receipt)
            claims = rejected["output"]["claims"]
            claims[:] = [claim for claim in claims if claim["metric_id"] != missing]
            claims.append(self.candidate(["portfolio.value_exposure"])["claims"][0])
            with self.subTest(missing=missing), self.assertRaisesRegex(ValueError, f"omitted required available metrics: {missing}"):
                tiltwise.accept(self.path, rejected)
            self.assertEqual((self.path / "state.json").read_bytes(), before)
            self.assertFalse((self.path / "returns" / f'{receipt["job_id"]}.json').exists())
            self.assertFalse((self.path / "candidates").exists())
        tiltwise.accept(self.path, receipt)
        critic = tiltwise.next_job(self.path)["job"]
        context = json.loads(critic["prompt"].rsplit("\n", 1)[1])
        self.assertEqual(context["required_claim_ids"], required)

    def test_writer_coverage_excludes_unavailable_and_optional_metrics(self):
        for units, month, count in (("source", "2020-02", 3), ("percent", "2020-01", 5), ("decimal", "2020-02", 7)):
            with self.subTest(units=units, month=month):
                required = self.calculated_evidence(units=units, month=month, scenario_count=0)
                self.assertEqual(len(required), count)
                self.assertTrue(any(item["metric_id"] == "horizon.12.portfolio" for item in self.evidence["unavailable"]))
                self.assertIn("portfolio.value_exposure", self.evidence["metrics"])
                candidate = self.candidate(required)
                self.assertEqual(tiltwise.validate_output("writer", candidate, self.evidence), candidate)
                job = tiltwise.build_job(self.path, self.state)
                context = json.loads(job["prompt"].rsplit("\n", 1)[1])
                self.assertEqual(context["required_claim_ids"], required)

    def test_writer_schema_capacity_covers_every_requested_scenario(self):
        required = self.calculated_evidence(scenario_count=7)
        self.assertEqual(len(required), 28)
        tiltwise.accept(self.path, self.receipt(self.analysis()))
        receipt = self.receipt(self.candidate(required))
        job = tiltwise.next_job(self.path)["job"]
        bounds = job["schema"]["properties"]["claims"]
        self.assertEqual((bounds["minItems"], bounds["maxItems"]), (28, 28))
        context = json.loads(job["prompt"].rsplit("\n", 1)[1])
        self.assertEqual(context["required_claim_ids"], required)
        excessive = copy.deepcopy(receipt)
        excessive["output"]["claims"].append(self.candidate(["portfolio.value_exposure"])["claims"][0])
        with self.assertRaisesRegex(ValueError, "3 to 28"):
            tiltwise.accept(self.path, excessive)
        tiltwise.accept(self.path, receipt)

    def test_resume_idempotency_and_exact_review_release(self):
        receipt = self.receipt(self.analysis())
        job_id = receipt["job_id"]
        tiltwise.pause_resume(self.path, True)
        self.assertIsNone(tiltwise.next_job(self.path)["job"])
        tiltwise.pause_resume(self.path, False)
        self.assertEqual(tiltwise.next_job(self.path)["job"]["job_id"], job_id)
        tiltwise.accept(self.path, receipt)
        self.assertTrue(tiltwise.accept(self.path, receipt)["idempotent"])
        tiltwise.accept(self.path, self.receipt(self.candidate()))
        with self.assertRaisesRegex(ValueError, "review"):
            tiltwise.release(self.path, "Test owner")
        for _ in range(4):
            tiltwise.accept(self.path, self.receipt({"verdict": "pass", "findings": []}))
        self.assertEqual(tiltwise.status(self.path)["status"], "ready")
        tiltwise.release(self.path, "Test owner")
        self.assertTrue(tiltwise.release(self.path, "Test owner")["idempotent"])
        self.assertTrue((self.path / "delivery" / "brief.html").is_file())
        with patch.object(tiltwise, "operating_version", return_value={"unit-test": "updated"}):
            self.assertEqual(tiltwise.status(self.path)["status"], "released")
        (self.path / "delivery" / "brief.html").write_text("tampered", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "delivery changed"):
            tiltwise.release(self.path, "Test owner")

    def test_wrong_value_stale_return_and_evidence_change_block(self):
        tiltwise.accept(self.path, self.receipt(self.analysis()))
        candidate = self.candidate()
        candidate["claims"][0]["value"] = "999"
        with self.assertRaisesRegex(ValueError, "does not reproduce"):
            tiltwise.accept(self.path, self.receipt(candidate))
        receipt = self.receipt(self.candidate())
        receipt["evidence_sha256"] = "wrong"
        with self.assertRaisesRegex(ValueError, "mismatched"):
            tiltwise.accept(self.path, receipt)
        changed = dict(self.evidence)
        changed["month"] = "2026-09"
        tiltwise.atomic(self.path / "evidence.json", changed)
        with self.assertRaisesRegex(ValueError, "evidence changed"):
            tiltwise.status(self.path)

    def test_rejected_handoffs_preserve_pending_job_and_state(self):
        analyst = self.receipt(self.analysis())
        rejected = []
        unknown = copy.deepcopy(analyst)
        unknown["output"]["focus_metrics"] = ["unknown.metric"]
        rejected.append(unknown)
        wrong_label = copy.deepcopy(analyst)
        wrong_label["host"]["agent_label"] = "another-job"
        rejected.append(wrong_label)
        extra = copy.deepcopy(analyst)
        extra["output"]["unrequested"] = "extra"
        rejected.append(extra)
        before = (self.path / "state.json").read_bytes()
        for receipt in rejected:
            with self.subTest(receipt=receipt), self.assertRaises(ValueError):
                tiltwise.accept(self.path, receipt)
            self.assertEqual((self.path / "state.json").read_bytes(), before)
            self.assertFalse((self.path / "returns").exists())
        tiltwise.accept(self.path, analyst)
        writer = self.receipt(self.candidate())
        before = (self.path / "state.json").read_bytes()
        for alteration in ("duplicate", "value", "prose"):
            receipt = copy.deepcopy(writer)
            if alteration == "duplicate":
                receipt["output"]["claims"][1] = receipt["output"]["claims"][0]
            elif alteration == "value":
                receipt["output"]["claims"][0]["value"] = "2.50"
            else:
                receipt["output"]["summary"] = "Unsupported 99 percent."
            with self.subTest(alteration=alteration), self.assertRaises(ValueError):
                tiltwise.accept(self.path, receipt)
            self.assertEqual((self.path / "state.json").read_bytes(), before)
            self.assertFalse((self.path / "candidates").exists())

    def test_repairs_invalidate_reviews_and_stop_at_budget(self):
        self.prepare_candidate()
        for version in range(1, 4):
            tiltwise.accept(self.path, self.receipt({"verdict": "pass", "findings": []}))
            tiltwise.accept(self.path, self.receipt({"verdict": "revise", "findings": ["Clarify the limits."]}))
            if version < 3:
                tiltwise.accept(self.path, self.receipt(self.candidate()))
                self.assertEqual(tiltwise.status(self.path)["reviews"], [])
        self.assertEqual(tiltwise.status(self.path)["status"], "blocked")
        self.assertIsNone(tiltwise.next_job(self.path)["job"])

    def test_interrupted_state_replace_preserves_the_resumable_dispatch(self):
        receipt = self.receipt(self.analysis())
        before = (self.path / "state.json").read_bytes()
        with patch.object(tiltwise.os, "replace", side_effect=OSError("interrupted state replacement")):
            with self.assertRaisesRegex(OSError, "interrupted"):
                tiltwise.pause_resume(self.path, True)
        self.assertEqual((self.path / "state.json").read_bytes(), before)
        self.assertFalse((self.path / "write.lock").exists())
        self.assertEqual(tiltwise.next_job(self.path)["job"]["job_id"], receipt["job_id"])
        tiltwise.pause_resume(self.path, True)
        paused = (self.path / "state.json").read_bytes()
        with self.assertRaisesRegex(ValueError, "no active dispatch"):
            tiltwise.accept(self.path, receipt)
        self.assertEqual((self.path / "state.json").read_bytes(), paused)
        tiltwise.pause_resume(self.path, False)
        self.assertEqual(tiltwise.next_job(self.path)["job"]["job_id"], receipt["job_id"])
        tiltwise.accept(self.path, receipt)
        accepted = (self.path / "state.json").read_bytes()
        self.assertTrue(tiltwise.accept(self.path, receipt)["idempotent"])
        self.assertEqual((self.path / "state.json").read_bytes(), accepted)

    def test_lock_conflict_and_no_unchecked_numeric_prose(self):
        with tiltwise.locked(self.path):
            with self.assertRaisesRegex(ValueError, "locked"):
                tiltwise.next_job(self.path)
        candidate = self.candidate()
        candidate["summary"] = "The portfolio returned 999 percent."
        with self.assertRaisesRegex(ValueError, "numbers belong"):
            tiltwise.validate_output("writer", candidate, self.evidence)
        with self.assertRaisesRegex(ValueError, "requires concrete"):
            tiltwise.validate_output("controls-critic", {"verdict": "revise", "findings": []}, self.evidence)

    def test_html_escapes_untrusted_prose_without_changing_exact_values(self):
        self.prepare_candidate()
        state = tiltwise.load(self.path / "state.json")
        candidate = tiltwise.load(self.path / state["candidate_file"])
        candidate["title"] = '<script>alert("untrusted")</script>'
        tiltwise.atomic(self.path / state["candidate_file"], candidate)
        state["candidate_sha256"] = tiltwise.digest(candidate)
        before = (self.path / state["candidate_file"]).read_bytes()
        _, page = tiltwise.render(self.path, state)
        self.assertIn("&lt;script&gt;", page)
        self.assertNotIn("<script>", page)
        for metric in self.evidence["metrics"].values():
            self.assertIn(metric["value"], page)
        self.assertEqual((self.path / state["candidate_file"]).read_bytes(), before)

    def test_changed_accepted_analysis_cannot_feed_the_writer(self):
        tiltwise.accept(self.path, self.receipt(self.analysis()))
        tiltwise.atomic(self.path / "analysis.json", self.analysis() | {"summary": "Altered after acceptance."})
        with self.assertRaisesRegex(ValueError, "accepted analysis changed"):
            tiltwise.next_job(self.path)
        with patch.object(tiltwise, "operating_version", return_value={"unit-test": "updated"}):
            with self.assertRaisesRegex(ValueError, "operating code"):
                tiltwise.status(self.path)

    def test_export_reproduces_evidence_and_binds_actual_return_history(self):
        self.prepare_candidate()
        for _ in range(4):
            tiltwise.accept(self.path, self.receipt({"verdict": "pass", "findings": []}))
        tiltwise.release(self.path, "Test owner")
        destination = self.root / "export"
        tiltwise.export(self.path, destination)
        with patch.object(verify_delivery, "analyze", return_value=self.evidence):
            result = verify_delivery.verify(destination)
            self.assertEqual(result["accepted_agent_returns"], 6)
            with self.assertRaisesRegex(ValueError, "already exists"):
                tiltwise.export(self.path, destination)
            trace = tiltwise.load(destination / "agent-trace.json")
            trace["returns"][0]["host"]["workflow_run_id"] = "changed-after-export"
            tiltwise.atomic(destination / "agent-trace.json", trace)
            with self.assertRaisesRegex(ValueError, "receipt digest"):
                verify_delivery.verify(destination)

    def test_offline_verification_requires_complete_manifest_and_reproduction_bindings(self):
        self.prepare_candidate()
        for _ in range(4):
            tiltwise.accept(self.path, self.receipt({"verdict": "pass", "findings": []}))
        tiltwise.release(self.path, "Test owner")
        destination = self.root / "complete-export"
        tiltwise.export(self.path, destination)
        manifest = tiltwise.load(destination / "manifest.json")
        trace = tiltwise.load(destination / "agent-trace.json")
        reproduction = tiltwise.load(destination / "reproduction.json")
        for alteration in ("missing-file", "run-id", "source-digest", "operating-version"):
            with self.subTest(alteration=alteration):
                changed_manifest = copy.deepcopy(manifest)
                changed_trace = copy.deepcopy(trace)
                changed_reproduction = copy.deepcopy(reproduction)
                if alteration == "missing-file":
                    changed_manifest["files"].pop("brief.html")
                    changed_trace["state"]["release_manifest"] = changed_manifest
                elif alteration == "run-id":
                    changed_trace["state"]["run_id"] = "b" * 24
                elif alteration == "source-digest":
                    changed_reproduction["source_sha256"] = "different"
                else:
                    changed_reproduction["operating_version"] = {"unit-test": "different"}
                tiltwise.atomic(destination / "manifest.json", changed_manifest)
                tiltwise.atomic(destination / "agent-trace.json", changed_trace)
                tiltwise.atomic(destination / "reproduction.json", changed_reproduction)
                with patch.object(verify_delivery, "analyze", return_value=self.evidence):
                    with self.assertRaises(ValueError):
                        verify_delivery.verify(destination)
        with patch.object(verify_delivery, "analyze", return_value=self.evidence | {"month": "changed"}):
            with self.assertRaisesRegex(ValueError, "recomputed financial evidence"):
                verify_delivery.verify(destination)


class PackagingTests(unittest.TestCase):
    def test_package_preserves_development_history_without_host_checkpoints(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repository = root / "repository"
            repository.mkdir()
            tiltwise.git("init", "--initial-branch=final-project", root=repository)
            tiltwise.git("config", "core.autocrlf", "false", root=repository)
            tiltwise.git("config", "tiltwise.operator-note", "local-only", root=repository)
            (repository / "README.md").write_bytes(b"Reviewable evidence\r\n")
            tiltwise.git("add", "README.md", root=repository)
            tiltwise.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "--no-gpg-sign", "-m", "first", root=repository)
            first = tiltwise.git("rev-parse", "HEAD", root=repository)
            tiltwise.git("branch", "earlier", root=repository)
            tiltwise.git("tag", "reviewed", root=repository)
            tiltwise.git("update-ref", "refs/remotes/origin/earlier", first, root=repository)
            tiltwise.git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/earlier", root=repository)
            (repository / "README.md").write_bytes(b"Updated evidence\r\n")
            tiltwise.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "--no-gpg-sign", "-a", "-m", "second", root=repository)
            (repository / "checkpoint.private").write_text("Local session material", encoding="utf-8")
            tiltwise.git("add", "checkpoint.private", root=repository)
            tree = tiltwise.git("write-tree", root=repository)
            checkpoint = tiltwise.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit-tree", tree, "-m", "host checkpoint", root=repository)
            tiltwise.git("update-ref", "refs/agents/test/checkpoint", checkpoint, root=repository)
            tiltwise.git("read-tree", "HEAD", root=repository)
            (repository / "checkpoint.private").unlink()
            expected = tiltwise.git("rev-list", "--objects", "--branches", "--tags", "--remotes", root=repository)
            output = root / "review.zip"
            tiltwise.package(output, None, repository)
            with zipfile.ZipFile(output) as archive:
                self.assertNotIn("Tiltwise/.git/refs/agents/test/checkpoint", archive.namelist())
                self.assertFalse(any(name.startswith("Tiltwise/.git/logs/") for name in archive.namelist()))
                self.assertEqual(archive.read("Tiltwise/README.md"), b"Updated evidence\r\n")
                self.assertNotIn(b"local-only", archive.read("Tiltwise/.git/config"))
                archive.extractall(root / "extracted")
            extracted = root / "extracted" / "Tiltwise"
            self.assertEqual(tiltwise.git("rev-list", "--objects", "--branches", "--tags", "--remotes", root=extracted), expected)
            self.assertEqual(tiltwise.git("symbolic-ref", "refs/remotes/origin/HEAD", root=extracted), "refs/remotes/origin/earlier")
            self.assertEqual(tiltwise.git("rev-list", "--count", "HEAD", root=extracted), "2")
            self.assertEqual(tiltwise.git("rev-parse", "--is-shallow-repository", root=extracted), "false")
            tiltwise.git("fsck", "--full", root=extracted)
            with self.assertRaises(ValueError):
                tiltwise.git("cat-file", "-e", checkpoint, root=extracted)
            self.assertEqual(tiltwise.git("rev-parse", "refs/agents/test/checkpoint", root=repository), checkpoint)
            original_head = tiltwise.git("rev-parse", "HEAD", root=repository)
            identity = root / "identity.json"
            tiltwise.atomic(identity, {"name": "Packaging Test", "student_id": "TEST"})
            private_output = root / "TEST-aic.zip"
            result = tiltwise.package(private_output, identity, repository)
            self.assertEqual(result["public_head"], original_head)
            self.assertTrue(result["identity_included"])
            self.assertEqual(tiltwise.git("rev-parse", "HEAD", root=repository), original_head)
            with zipfile.ZipFile(private_output) as archive:
                self.assertTrue(archive.read("Tiltwise/README.md").startswith(b"Submitted by: Packaging Test | Student ID: TEST\n"))
                archive.extractall(root / "private-extracted")
            private_repository = root / "private-extracted" / "Tiltwise"
            self.assertEqual(tiltwise.git("rev-list", "--count", "HEAD", root=private_repository), "3")
            self.assertEqual(tiltwise.git("rev-parse", "HEAD^", root=private_repository), original_head)
            self.assertEqual(tiltwise.git("rev-parse", "refs/remotes/origin/earlier", root=private_repository), first)
            self.assertEqual(tiltwise.git("symbolic-ref", "refs/remotes/origin/HEAD", root=private_repository), "refs/remotes/origin/earlier")
            with self.assertRaises(ValueError):
                tiltwise.git("cat-file", "-e", checkpoint, root=private_repository)


class VersionPortabilityTests(unittest.TestCase):
    def test_operating_version_binds_agent_profiles_and_source_parser(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            dependencies = ["src/style_snapshot.py"]
            dependencies += [
                f".github/agents/tiltwise-{role}.agent.md"
                for role in (*tiltwise.ROLES, "operations", "improvement-evaluator")
            ]
            files = ["company.json", "src/analytics.py", "src/tiltwise.py", "src/qt_runtime.py", "src/qt_evolution.py", "src/verify_delivery.py", ".github/extensions/tiltwise/extension.mjs"]
            files += [f".github/skills/{name}/SKILL.md" for name in tiltwise.SKILLS]
            for name in files + dependencies:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes((tiltwise.ROOT / name).read_bytes())
            source = tiltwise.ROOT / "tests" / "fixtures" / "portfolios.csv"
            (root / "input.csv").write_bytes(source.read_bytes())
            with source.open(encoding="utf-8", newline="") as stream:
                columns = next(csv.reader(stream))[1:]
            request = {
                "source": "input.csv", "month": "2020-02", "units": "percent",
                "source_label": "Synthetic version fixture", "source_url": "https://example.invalid/synthetic",
                "retrieved_at": "2020-03-01", "horizons": [1, 3, 12], "scenarios": [],
                "portfolio": dict(zip(columns, ("1", "0", "0", "0", "0", "0"))),
                "benchmark": dict(zip(columns, ("0", "1", "0", "0", "0", "0"))),
            }
            tiltwise.atomic(root / "request.json", request)
            with patch.object(tiltwise, "ROOT", root), patch.object(tiltwise, "RUNS", root / ".tiltwise" / "runs"):
                original = tiltwise.intake(root / "request.json")
                run = Path(original["run_dir"])
                pending = tiltwise.next_job(run)["job"]
                before = (run / "state.json").read_bytes()
                for name in dependencies:
                    path = root / name
                    content = path.read_bytes()
                    path.write_bytes(content + b"\n")
                    with self.subTest(dependency=name):
                        with self.assertRaisesRegex(ValueError, "operating code, policy or skills changed"):
                            tiltwise.next_job(run)
                        self.assertEqual((run / "state.json").read_bytes(), before)
                        replacement = tiltwise.intake(root / "request.json")
                        self.assertNotEqual(replacement["run_id"], original["run_id"])
                        replacement_state = tiltwise.status(Path(replacement["run_dir"]))
                        self.assertIn(name, replacement_state["operating_version"])
                    path.write_bytes(content)
                self.assertEqual(tiltwise.next_job(run)["job"], pending)

    def test_operating_version_survives_checkout_line_endings(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            files = ["src/analytics.py", "src/style_snapshot.py", "src/tiltwise.py", "src/qt_runtime.py", "src/qt_evolution.py", "src/verify_delivery.py", ".github/extensions/tiltwise/extension.mjs"]
            files += [f".github/agents/tiltwise-{role}.agent.md" for role in (*tiltwise.ROLES, "operations", "improvement-evaluator")]
            files += [f".github/skills/{name}/SKILL.md" for name in tiltwise.SKILLS]
            for name in files:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"versioned text\n")
            tiltwise.atomic(root / "company.json", {"release_policy": {
                "clean_rounds": 2, "maximum_candidate_versions": 3,
                "independent_reviewers": ["evidence-critic", "controls-critic"],
            }})
            with patch.object(tiltwise, "ROOT", root):
                expected = tiltwise.operating_version()
                for path in root.rglob("*"):
                    if path.is_file():
                        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
                self.assertEqual(tiltwise.operating_version(), expected)
                (root / "src" / "analytics.py").write_bytes(b"changed version\n")
                self.assertNotEqual(tiltwise.operating_version(), expected)


if __name__ == "__main__":
    unittest.main()
