import copy
import hashlib
import json
import shutil
import uuid
from pathlib import Path

from .common import QTError, atomic, canonical, digest, inside, keys, load, locked, package_identity, require, sha, text, utcnow


ALLOWED_PREFIXES = ("skills/", "scripts/", "runtime/", "agents/", "references/")
PLAN_KEYS = {"issue", "hypothesis", "change", "proposal_root", "proposer_context_id", "rollback_condition", "signals", "cases", "criteria", "conditions"}
CASE_KEYS = {"case_id", "split", "run_dir", "role"}
RECEIPT_KEYS = {"case_id", "side", "conditions_sha256", "output", "error", "elapsed_seconds", "host"}


def sha_bytes(value):
    return hashlib.sha256(value).hexdigest()


def home():
    return Path.home() / ".kimi-code" / ".qt" / "evo"


class Evolution:
    def __init__(self, user_home, package):
        self.home = Path(user_home).resolve() / ".qt" / "evo"
        self.package = Path(package).resolve()
        self.home.mkdir(parents=True, exist_ok=True)

    def capture(self, plan_path):
        plan_path = Path(plan_path).resolve()
        plan = load(plan_path)
        keys(plan, PLAN_KEYS, "evolution plan")
        for field in ("issue", "hypothesis", "change", "proposer_context_id", "rollback_condition"):
            text(plan[field], field)
        keys(plan["criteria"], {"minimum_improved_cases", "maximum_elapsed_ratio"}, "criteria")
        require(type(plan["criteria"]["minimum_improved_cases"]) is int and plan["criteria"]["minimum_improved_cases"] >= 1, "invalid fixed acceptance criteria")
        require(type(plan["criteria"]["maximum_elapsed_ratio"]) in (int, float) and plan["criteria"]["maximum_elapsed_ratio"] >= 1, "invalid fixed acceptance criteria")
        keys(plan["conditions"], {"model_policy", "task_wait_seconds"}, "conditions")
        require(plan["conditions"]["model_policy"] == "same-host-default" and type(plan["conditions"]["task_wait_seconds"]) is int and plan["conditions"]["task_wait_seconds"] > 0, "permissions and execution conditions are fixed")
        proposal = Path(plan["proposal_root"]).resolve()
        baseline = package_identity(self.package)
        candidate = package_identity(proposal)
        changed = sorted(name for name in set(baseline["files"]) | set(candidate["files"]) if baseline["files"].get(name) != candidate["files"].get(name))
        require(0 < len(changed) <= 3 and all(name.startswith(ALLOWED_PREFIXES) for name in changed), "proposal must contain at most three allowed surface files")
        require(all(Path(name).suffix in (".md", ".txt") for name in changed), "instruction and role changes only")
        cases = plan["cases"]
        require(isinstance(cases, list) and len(cases) >= 3, "development, reserved, and regression cases are required")
        required_splits = {"development", "reserved", "regression"}
        ids = set()
        evidence = set()
        for case in cases:
            keys(case, CASE_KEYS, "case")
            case_id = text(case["case_id"], "case_id")
            require(case_id not in ids and case["split"] in required_splits, "case identifiers or preregistered splits are invalid")
            ids.add(case_id)
            source = Path(case["run_dir"]).resolve()
            if source.name == "runs":
                project_root = source.parents[1]
                state = load(project_root / ".qt" / "state.json")
                run_dir = source / state["run_id"]
            else:
                run_dir = source
                project_root = source.parents[2] if len(source.parents) > 2 else source.parent
                state = load(run_dir / "state.json") if (run_dir / "state.json").is_file() else load(project_root / "state.json")
            require(run_dir.is_dir() and (run_dir / "trace.jsonl").is_file(), "explicit project capture is incomplete")
            lock = project_root / ".qt" / "controller.lock"
            require(not lock.exists(), "active project controller lock prevents capture")
            trace = run_dir / "trace.jsonl"
            state_path = project_root / ".qt" / "state.json"
            if not state_path.is_file():
                state_path = run_dir / "state.json"
            artifacts = {"state.json": {"sha256": sha(state_path), "content": state}, "trace.jsonl": {"sha256": sha(trace), "content": trace.read_bytes().decode("utf-8")}}
            for rel, item in state.get("verified_artifacts", {}).items():
                require(isinstance(rel, str) and isinstance(item, dict) and isinstance(item.get("sha256"), str), "invalid linked project artifact")
                path = inside(project_root, rel)
                require(sha(path) == item["sha256"], "project artifact hash mismatch")
            fingerprint = digest({"run_id": state.get("run_id"), "inputs": state.get("inputs", {}), "candidate_id": state.get("candidate_id"), "package_version": state.get("package_version")})
            require(fingerprint not in evidence, "preregistered cases contain duplicated evidence")
            evidence.add(fingerprint)
            case["capture"] = {"project_id": state.get("project_id"), "run_id": state.get("run_id"), "package_version": copy.deepcopy(state.get("package_version")), "state_revision": state.get("state_revision"), "artifacts": artifacts}
        require(required_splits <= {case["split"] for case in cases}, "all preregistered splits are required")
        plan_hash = digest(plan)
        root = self.home / "captures"
        root.mkdir(parents=True, exist_ok=True)
        for existing in root.iterdir():
            state_path = existing / "state.json"
            if state_path.is_file():
                state = load(state_path)
                if state.get("plan_sha256") == plan_hash:
                    self.verify(existing, state)
                    return {"evolution_dir": str(existing), "baseline_id": state["baseline_id"], "candidate_id": state["candidate_id"], "deduplicated": True}
                require(state.get("reserved_viewed") is False, "proposal differs from an earlier preregistered plan")
        capture_id = uuid.uuid4().hex
        directory = root / capture_id
        directory.mkdir()
        package_dir = self.home / "packages"
        package_dir.mkdir(parents=True, exist_ok=True)
        for identity, source in ((baseline, self.package), (candidate, proposal)):
            destination = package_dir / identity["sha256"]
            if not destination.exists():
                shutil.copytree(source, destination, ignore=shutil.ignore_patterns("__pycache__", ".qt", ".git"))
        state = {"schema_version": 1, "capture_id": capture_id, "plan": plan, "plan_sha256": plan_hash, "baseline_id": baseline["sha256"], "candidate_id": candidate["sha256"], "baseline_version": baseline["version"], "changed_files": changed, "status": "captured", "receipts": {}, "review": None, "reserved_viewed": False, "created_at": utcnow()}
        atomic(directory / "state.json", state)
        return {"evolution_dir": str(directory), "baseline_id": baseline["sha256"], "candidate_id": candidate["sha256"], "deduplicated": False}

    def read(self, directory):
        directory = Path(directory).resolve()
        state = load(directory / "state.json")
        self.verify(directory, state)
        return state

    def verify(self, directory, state):
        require(state.get("schema_version") == 1, "unsupported evolution capture")
        require(digest(state["plan"]) == state["plan_sha256"], "frozen capture plan integrity mismatch")
        for case in state["plan"]["cases"]:
            capture = case.get("capture")
            require(isinstance(capture, dict) and set(capture.get("artifacts", {})) == {"state.json", "trace.jsonl"}, "frozen project capture is incomplete")
            for name, artifact in capture["artifacts"].items():
                require(isinstance(artifact, dict) and set(artifact) == {"sha256", "content"}, "frozen project artifact is invalid")
                content = canonical(artifact["content"]) if name == "state.json" else artifact["content"].encode("utf-8")
                require(sha_bytes(content) == artifact["sha256"], "frozen project artifact integrity mismatch")
        for identity in (state["baseline_id"], state["candidate_id"]):
            package = self.home / "packages" / identity
            require(package.is_dir() and package_identity(package)["sha256"] == identity, "frozen package integrity mismatch")

    def evaluate(self, directory):
        state = self.read(directory)
        return {"capture_id": state["capture_id"], "comparison": {"eligible": False, "reason": "Native host execution and independent evidence verification are unavailable"}, "jobs": []}

    def bind(self, directory, workflow_run_id):
        text(workflow_run_id, "workflow run id")
        state = self.read(directory)
        with locked(directory):
            state = self.read(directory)
            current = state.get("workflow_run_id")
            require(current in (None, workflow_run_id), "capture is bound to another native workflow")
            state["workflow_run_id"] = workflow_run_id
            atomic(Path(directory) / "state.json", state)
        return state

    def job(self, directory, case_id, side):
        require(side in ("baseline", "candidate"), "invalid comparison side")
        state = self.read(directory)
        case = next((item for item in state["plan"]["cases"] if item["case_id"] == case_id), None)
        require(case is not None, "unknown preregistered case")
        if case["split"] == "reserved":
            state["reserved_viewed"] = True
            atomic(Path(directory) / "state.json", state)
        package = self.home / "packages" / state[side + "_id"]
        conditions = {"case": case_id, "split": case["split"], "role": case["role"], "conditions": state["plan"]["conditions"]}
        return {"job_id": digest({"capture": state["capture_id"], "case": case_id, "side": side}), "case_id": case_id, "side": side, "conditions_sha256": digest(conditions), "prompt": (package / "references" / "evolution.md").read_text(encoding="utf-8") if (package / "references" / "evolution.md").is_file() else json.dumps(conditions, sort_keys=True)}

    def record(self, directory, receipt):
        keys(receipt, RECEIPT_KEYS, "comparison receipt")
        self.read(directory)
        raise QTError("comparison recording is disabled until host.corroborate evidence verification is implemented")

    def comparison(self, directory):
        state = self.read(directory)
        outcomes = []
        for case in state["plan"]["cases"]:
            pair = [state["receipts"].get(case["case_id"] + ":" + side) for side in ("baseline", "candidate")]
            if not all(pair):
                continue
            baseline, candidate = [item["value"] for item in pair]
            outcomes.append({"case_id": case["case_id"], "split": case["split"], "baseline_ok": bool(baseline["output"]) and not baseline["error"], "candidate_ok": bool(candidate["output"]) and not candidate["error"], "baseline_elapsed": baseline["elapsed_seconds"], "candidate_elapsed": candidate["elapsed_seconds"]})
        splits = {item["split"] for item in outcomes}
        eligible = len(outcomes) == len(state["plan"]["cases"]) and {"development", "reserved", "regression"} <= splits and all(item["baseline_ok"] and item["candidate_ok"] for item in outcomes)
        return {"eligible": eligible, "outcomes": outcomes}

    def review_job(self, directory):
        self.read(directory)
        raise QTError("independent review jobs are disabled until native host evidence is verifiable")

    def review(self, directory, packet):
        self.read(directory)
        raise QTError("independent review is disabled until a distinct host reviewer attestation can be verified")

    def decide(self, directory, choice, owner, reason, version=None):
        text(owner, "owner")
        text(reason, "decision reason")
        state = self.read(directory)
        require(choice in ("adopt", "retain", "rollback"), "invalid owner decision")
        if choice != "retain":
            raise QTError("adoption and rollback are disabled until verified host evidence and a cross-platform package transaction exist")
        state["status"] = "retained"
        state["decision"] = {"choice": choice, "owner": owner, "reason": reason}
        atomic(Path(directory) / "state.json", state)
        return state

    def decision(self, directory, choice, owner, reason, version=None):
        return self.decide(directory, choice, owner, reason, version)

    def rollback(self, directory, owner, reason):
        self.read(directory)
        raise QTError("rollback is disabled until a verified cross-platform package transaction is implemented")

    def repair_install(self, choice, owner, reason):
        require(choice in ("restore-old", "finish-new"), "repair choice must be restore-old or finish-new")
        raise QTError("installation repair is disabled until a verified cross-platform package transaction is implemented")
    def status(self, directory):
        state = self.read(directory)
        return {"status": state["status"], "comparison": self.comparison(directory), "baseline_id": state["baseline_id"], "candidate_id": state["candidate_id"]}
