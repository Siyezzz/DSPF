import copy
import json
import os
import shutil
import uuid
from datetime import datetime, timezone
from pathlib import Path

from .common import QTError, atomic, atomic_bytes, canonical, digest, inside, keys, load, locked, package_identity, relative, require, sha, text, timestamp, utcnow
from .config import read_bars, read_config
from .gates import CRITIC_ROLES, GENERATOR_ROLES, artifacts, delivery_manifest, envelope, merge_reports, observed, review
from .numerical import BUNDLE_FILES, verify_bundle


TERMINAL = ("COMPLETED", "EXHAUSTED", "CANCELLED")


class Controller:
    def __init__(self, project, package=None, clock=None):
        self.project = Path(project).resolve()
        require(self.project.is_dir(), "project must be an existing directory")
        self.root = self.project / ".qt"
        self.package = Path(package or Path(__file__).resolve().parents[1]).resolve()
        self.clock = clock or (lambda: datetime.now(timezone.utc))

    def now(self):
        value = self.clock()
        require(value.tzinfo is not None, "controller clock must be timezone-aware")
        return value

    def read(self):
        state = load(self.root / "state.json")
        require(state["schema_version"] == 1 and type(state["state_revision"]) is int, "invalid authoritative checkpoint")
        previous = ""
        for sequence, event in enumerate(state["events"], 1):
            record = {key: value for key, value in event.items() if key != "sha256"}
            require(event["sequence"] == sequence and event["previous_sha256"] == previous and digest(record) == event["sha256"], "checkpoint event chain is inconsistent")
            previous = event["sha256"]
        return state

    def anchors(self, state, verify_artifacts=True):
        identity = package_identity(self.package)
        require({"version": identity["version"], "sha256": identity["sha256"]} == state["package_version"], "package version/hash differs from run; restore its exact release")
        for item in state["inputs"].values():
            path = Path(item["path"])
            require(path.is_file() and sha(path) == item["sha256"], "frozen input bytes changed or missing")
        if verify_artifacts:
            for name, entry in state["verified_artifacts"].items():
                require(sha(inside(self.project, name)) == entry["sha256"], f"verified artifact changed: {name}")

    def event(self, state, kind, details):
        previous = state["events"][-1]["sha256"] if state["events"] else ""
        event = {"sequence": len(state["events"]) + 1, "previous_sha256": previous, "at": self.now().isoformat(), "kind": kind, "revision": state["state_revision"], "run_id": state["run_id"], "candidate_id": state["candidate_id"], "details": details}
        event["sha256"] = digest(event)
        state["events"].append(event)

    def save(self, state, kind, details):
        state["state_revision"] += 1
        self.event(state, kind, details)
        atomic(self.root / "state.json", state)
        self.repair_trace(state)

    def repair_trace(self, state):
        atomic_bytes(self.root / "trace.jsonl", b"".join(canonical(event) for event in state["events"]))

    def run_root(self, state):
        return self.root / "runs" / state["run_id"]

    def add_job(self, state, role, parent=""):
        stage = digest({"run": state["run_id"], "candidate": state["candidate_id"], "round": state["round"], "role": role})[:24]
        job = {"job_id": stage, "stage_id": stage, "role": role, "round": state["round"], "candidate_id": state["candidate_id"], "request_id": uuid.uuid4().hex, "parent_job_id": parent, "status": "pending", "attempts": [], "active_attempt": None, "receipt": None, "output_prefix": f".qt/work/{state['candidate_id']}/{stage}"}
        state["jobs"][stage] = job
        state["current_jobs"].append(stage)
        return stage

    def plan(self, state, stage):
        state["stage"] = stage
        state["current_jobs"] = []
        lead = self.add_job(state, "qt-generator" if stage == "generation" else "qt-critic")
        for role in GENERATOR_ROLES if stage == "generation" else CRITIC_ROLES:
            self.add_job(state, role, lead)
        state["active_role"] = state["jobs"][lead]["role"]
        state["active_request_id"] = state["jobs"][lead]["request_id"]
        state["next_step"] = "dispatch_lead"

    def initialize(self, config_path, session, root_agent, parent_run=None, new_info=None, expected_revision=None):
        text(session, "host session")
        text(root_agent, "root agent")
        config_path = Path(config_path).resolve()
        config, data = read_config(config_path)
        read_bars(data, config)
        identity = package_identity(self.package)
        with locked(self.root):
            if (self.root / "state.json").exists():
                existing = self.read()
                if parent_run is None:
                    require(existing["host_session_id"] == session and existing["root_agent_id"] == root_agent, "existing run belongs to a different host session or root agent")
                    self.anchors(existing)
                    require(existing["inputs"]["config"]["sha256"] == sha(config_path) and existing["inputs"]["data"]["sha256"] == sha(data), "existing project run has different inputs; use a linked update")
                    return {"deduplicated": True, "state": existing}
                require(type(expected_revision) is int and existing["state_revision"] == expected_revision, "stale expected revision")
                self.anchors(existing)
                require(existing["status"] == "COMPLETED" and existing["run_id"] == parent_run, "linked update requires the current completed parent")
                require(load(inside(self.project, existing["delivery_manifest"])) == delivery_manifest(existing), "parent manifest is invalid")
                require(new_info and new_info["sha256"] not in existing["update_evidence"], "linked update needs genuinely new, deduplicated information")
                atomic(self.run_root(existing) / "state.json", existing)
                atomic_bytes(self.run_root(existing) / "trace.jsonl", b"".join(canonical(event) for event in existing["events"]))
            now = self.now().isoformat()
            run_id = uuid.uuid4().hex
            candidate_id = uuid.uuid4().hex
            inputs = {"config": {"path": str(config_path), "sha256": sha(config_path)}, "data": {"path": str(data), "sha256": sha(data)}}
            state = {"schema_version": 1, "case_id": digest({"project": str(self.project), "config": sha(config_path)})[:24], "run_id": run_id, "mandate": config["mandate"], "status": "IN_PROGRESS", "state_revision": 0, "started_at": now, "round": 1, "candidate_id": candidate_id, "candidate": None, "candidate_history": [], "package_version": {"version": identity["version"], "sha256": identity["sha256"]}, "package_files": identity["files"], "inputs": inputs, "input_manifest_hash": digest(inputs), "policy": config["policy"], "budgets": {"elapsed_seconds": "0", "attempts_used": 0, "rounds_used": 1}, "host_session_id": session, "root_agent_id": root_agent, "jobs": {}, "current_jobs": [], "host_agents": [], "trials": [], "open_findings": [], "resolved_findings": [], "reviews": [], "verified_artifacts": {}, "events": [], "parent_run_id": parent_run, "update_evidence": ([*existing["update_evidence"], new_info["sha256"]] if parent_run else []), "stop_reason": None, "delivery_manifest": None}
            self.run_root(state).mkdir(parents=True)
            atomic_bytes(self.run_root(state) / "input-config.json", config_path.read_bytes())
            if new_info:
                frozen = self.run_root(state) / "new-information.bin"
                atomic_bytes(frozen, Path(new_info["path"]).read_bytes())
                self.record_file(state, frozen, "new-information")
            self.plan(state, "generation")
            self.save(state, "INIT", {"parent_run_id": parent_run})
            return {"deduplicated": False, "state": state}

    def budget(self, state):
        if state["status"] in TERMINAL:
            return None
        elapsed = (self.now() - timestamp(state["started_at"])).total_seconds()
        require(elapsed >= 0, "wall clock moved before run creation")
        state["budgets"]["elapsed_seconds"] = str(elapsed)
        reason = None
        if elapsed >= state["policy"]["max_elapsed_seconds"]:
            reason = "elapsed wall-clock budget exhausted (pause and downtime included)"
        if state["round"] > state["policy"]["max_rounds"]:
            reason = "review round budget exhausted"
        for identity in state["current_jobs"]:
            job = state["jobs"][identity]
            if job["status"] == "running":
                attempt = job["attempts"][-1]
                if (self.now() - timestamp(attempt["started_at"])).total_seconds() >= state["policy"]["max_task_wait_seconds"]:
                    attempt.update({"outcome": "timed_out", "finished_at": self.now().isoformat()})
                    job["status"] = "pending"
                    job["active_attempt"] = None
                    for child in state["jobs"].values():
                        if child["parent_job_id"] == identity and child["status"] == "running":
                            child["attempts"][-1].update({"outcome": "parent_timed_out", "finished_at": self.now().isoformat()})
                            child["status"] = "pending"
                            child["active_attempt"] = None
                    self.event(state, "TASK_TIMEOUT", {"stage_id": identity})
            if job["status"] == "pending" and len(job["attempts"]) >= state["policy"]["max_stage_attempts"]:
                reason = "stage attempt budget exhausted"
        if reason:
            state["status"] = "EXHAUSTED"
            state["stop_reason"] = reason
            state["next_step"] = "terminal"
        return reason

    def mutate(self, revision, operation):
        with locked(self.root):
            state = self.read()
            require(type(revision) is int and revision == state["state_revision"], "stale expected revision")
            require(state["status"] not in TERMINAL, "terminal run is immutable")
            self.anchors(state)
            before = copy.deepcopy(state)
            reason = self.budget(state)
            if reason:
                self.save(state, "EXHAUSTED", {"reason": reason})
                return {"state": state, "exhausted": True}
            checked = copy.deepcopy(state)
            try:
                result, event, details = operation(state)
            except Exception:
                if checked["candidate"] is None:
                    orphan = self.run_root(checked) / "candidates" / checked["candidate_id"]
                    if orphan.exists():
                        shutil.rmtree(orphan)
                if checked != before:
                    self.save(checked, "BUDGET_CHECK", {})
                raise
            self.save(state, event, details)
            return {"state": state, "result": result}

    def available(self, state):
        if state["status"] != "IN_PROGRESS":
            return []
        result = []
        for identity in state["current_jobs"]:
            job = state["jobs"][identity]
            if job["status"] != "pending":
                continue
            if job["parent_job_id"] and state["jobs"][job["parent_job_id"]]["status"] != "running":
                continue
            result.append(self.brief(state, job))
        return result

    def brief(self, state, job):
        required = list(GENERATOR_ROLES if job["role"] == "qt-generator" else CRITIC_ROLES if job["role"] == "qt-critic" else [])
        return dict(job) | {"native_description_marker": "QT/" + "/".join(job[key] for key in ("request_id", "candidate_id", "stage_id", "role")), "package_version": state["package_version"], "input_manifest_hash": state["input_manifest_hash"], "config": state["inputs"]["config"]["path"], "project": str(self.project), "required_specialists": required, "frozen_candidate": state["candidate"], "open_findings": state["open_findings"], "role_profile": str(self.package / "agents" / (job["role"] + ".md")), "host_contract": str(self.package / "references" / "host-contract.md"), "expected_revision": state["state_revision"], "result_envelope": {key: job[key] for key in ("request_id", "candidate_id", "role", "round", "stage_id")} | {"attempt_id": job["active_attempt"], "package_version": state["package_version"], "artifacts": [], "payload": {}}}

    def status(self):
        state = self.read()
        return {"state": state, "eligible_jobs": self.available(state), "elapsed_seconds_now": str((self.now() - timestamp(state["started_at"])).total_seconds()), "note": "read-only; transition commands enforce wall/task deadlines"}

    def begin(self, revision, job_id, packet):
        def operation(state):
            require(state["status"] == "IN_PROGRESS", "dispatch requires IN_PROGRESS")
            require(job_id in {job["job_id"] for job in self.available(state)}, "job is not eligible")
            job = state["jobs"][job_id]
            observed(self.project, state, job, packet, {"running"})
            require(packet["agent_id"] not in state["host_agents"], "host agent identity already used; each attempt requires a fresh task/context")
            require(len(job["attempts"]) < state["policy"]["max_stage_attempts"], "attempt budget exhausted")
            attempt = {"attempt_id": uuid.uuid4().hex, "number": len(job["attempts"]) + 1, "started_at": self.now().isoformat(), "dispatch_revision": state["state_revision"] + 1, "outcome": "running", "observation": packet}
            job["attempts"].append(attempt)
            job["active_attempt"] = attempt["attempt_id"]
            job["status"] = "running"
            for child in state["jobs"].values():
                if child["parent_job_id"] == job_id and child["status"] == "accepted":
                    child["status"] = "pending"
                    child["receipt"] = None
                    child["request_id"] = uuid.uuid4().hex
            state["host_agents"].append(packet["agent_id"])
            state["budgets"]["attempts_used"] += 1
            return self.brief(state, job), "DISPATCH", {"stage_id": job_id, "attempt_id": attempt["attempt_id"], "agent_id": packet["agent_id"], "parent_agent_id": packet["parent_agent_id"]}
        return self.mutate(revision, operation)

    def record_file(self, state, path, kind):
        name = relative(self.project, path)
        value = {"sha256": sha(path), "kind": kind}
        require(name not in state["verified_artifacts"] or state["verified_artifacts"][name] == value, "verified file cannot be replaced")
        state["verified_artifacts"][name] = value
        return name

    def quarantine(self, result_path, packet, reason):
        destination = self.root / "quarantine" / uuid.uuid4().hex
        destination.mkdir(parents=True)
        atomic_bytes(destination / "result.json", Path(result_path).read_bytes())
        atomic(destination / "host.json", packet)
        atomic(destination / "reason.json", {"reason": reason})
        return {"quarantined": True, "reason": reason, "path": str(destination)}

    def stale(self, revision, job_id, result_path, packet):
        with locked(self.root):
            state = self.read()
            result = load(result_path)
            job = state["jobs"].get(job_id)
            if job is None or job_id not in state["current_jobs"] or job["status"] == "accepted" or result.get("request_id") != job["request_id"] or result.get("candidate_id") != state["candidate_id"] or result.get("attempt_id") != job["active_attempt"]:
                return self.quarantine(result_path, packet, "stale, superseded or duplicate delivery")
        return None

    def accept(self, revision, job_id, result_path, packet):
        stale = self.stale(revision, job_id, result_path, packet)
        if stale:
            return stale
        result = load(result_path)

        def operation(state):
            require(state["status"] == "IN_PROGRESS" and job_id in state["current_jobs"], "return requires current IN_PROGRESS stage")
            job = state["jobs"][job_id]
            require(job["status"] == "running", "return requires a running attempt")
            observed(self.project, state, job, packet, {"completed"})
            started = job["attempts"][-1]["observation"]
            require(all(packet[key] == started[key] for key in ("session_id", "agent_id", "parent_agent_id", "task_id")), "completed native identity differs from dispatch")
            envelope(state, job, result)
            source_files = artifacts(self.project, state, job, result)
            children = [item for item in state["jobs"].values() if item["parent_job_id"] == job_id]
            if children:
                require(all(item["status"] == "accepted" for item in children), "full specialist team must return before lead integration")
            payload = result["payload"]
            if job["role"] in GENERATOR_ROLES:
                keys(payload, {"summary", "evidence"}, "generator specialist payload")
                text(payload["summary"], "specialist summary")
                require(isinstance(payload["evidence"], list) and payload["evidence"] and all(item in source_files for item in payload["evidence"]), "specialist evidence must reference submitted artifacts")
            elif job["role"] == "qt-generator":
                keys(payload, {"bundle", "summary", "resolved_findings"}, "generator payload")
                text(payload["summary"], "generator summary")
                resolutions = payload["resolved_findings"]
                require(isinstance(resolutions, list), "resolved_findings must be an array")
                for resolution in resolutions:
                    keys(resolution, {"id", "resolution"}, "finding resolution")
                    text(resolution["resolution"], "repair explanation")
                require(len(resolutions) == len(state["open_findings"]) and {item["id"] for item in resolutions} == {item["id"] for item in state["open_findings"]}, "repair must address every open finding explicitly")
                self.freeze_candidate(state, job, payload["bundle"], resolutions)
            else:
                review(payload, set(state["candidate"]["files"]))
                if job["role"] == "qt-critic":
                    merged = [load(inside(self.project, item["receipt"]))["payload"] for item in children]
                    merge_reports(payload, merged)
            directory = self.run_root(state) / "artifacts" / job["active_attempt"]
            directory.mkdir(parents=True, exist_ok=True)
            for index, (name, expected) in enumerate(source_files.items()):
                target = directory / f"worker-{index:03d}-{Path(name).name}"
                atomic_bytes(target, inside(self.project, name).read_bytes())
                require(sha(target) == expected, "artifact changed while accepting")
                self.record_file(state, target, "review" if job["role"] in (*CRITIC_ROLES, "qt-critic") else "specialist")
            atomic(directory / "result.json", result)
            atomic(directory / "host.json", packet)
            transcript = inside(self.project, packet["transcript"]["path"])
            atomic_bytes(directory / "host-evidence.bin", transcript.read_bytes())
            require(sha(directory / "host-evidence.bin") == packet["transcript"]["sha256"], "host evidence changed while accepting")
            job["receipt"] = self.record_file(state, directory / "result.json", "result")
            self.record_file(state, directory / "host.json", "host")
            self.record_file(state, directory / "host-evidence.bin", "transcript")
            job["status"] = "accepted"
            job["attempts"][-1].update({"outcome": "accepted", "finished_at": self.now().isoformat()})
            job["active_attempt"] = None
            if job["role"] == "qt-generator":
                self.plan(state, "review")
                self.event(state, "GATE_PASS", {"candidate": state["candidate_id"], "repeatability": state["candidate"]["repeatability"]})
            elif job["role"] == "qt-critic":
                self.review_round(state, job, payload, children)
            return {"accepted": True, "stage_id": job_id}, "RETURN", {"stage_id": job_id, "role": job["role"], "agent_id": packet["agent_id"]}
        return self.mutate(revision, operation)

    def freeze_candidate(self, state, job, name, resolutions):
        path = inside(self.project, name + "/bundle.json").parent
        require(relative(self.project, path).startswith(job["output_prefix"] + "/"), "candidate bundle must be within lead write scope")
        verified = verify_bundle(path, state["inputs"]["config"]["path"], resolutions=resolutions)
        frozen = self.run_root(state) / "candidates" / state["candidate_id"]
        if frozen.exists():
            referenced = any(name.startswith(relative(self.project, frozen) + "/") for name in state["verified_artifacts"])
            require(not referenced, "candidate is already frozen")
            quarantine = self.root / "quarantine" / ("orphan-candidate-" + uuid.uuid4().hex)
            quarantine.parent.mkdir(parents=True, exist_ok=True)
            os.replace(frozen, quarantine)
        frozen.mkdir(parents=True)
        for name_ in (*BUNDLE_FILES, "bundle.json"):
            atomic_bytes(frozen / name_, (path / name_).read_bytes())
        reproduced = verify_bundle(frozen, state["inputs"]["config"]["path"], resolutions=resolutions)
        require(reproduced == verified, "candidate changed while freezing")
        files = {relative(self.project, frozen / name_): sha(frozen / name_) for name_ in (*BUNDLE_FILES, "bundle.json")}
        for name_ in files:
            self.record_file(state, self.project / name_, "candidate")
        state["candidate"] = verified | {"files": files, "directory": relative(self.project, frozen), "resolutions": copy.deepcopy(resolutions)}
        state["trials"].extend([item | {"candidate_id": state["candidate_id"]} for item in verified["trials"]])
        state["resolved_findings"].extend(state["open_findings"])
        state["open_findings"] = []

    def review_round(self, state, job, payload, children):
        clean = payload["verdict"] == "ACCEPT" and not any(item["severity"] in ("BLOCKING", "MAJOR") for item in payload["findings"])
        state["open_findings"] = payload["findings"]
        record = {"round": state["round"], "candidate_id": state["candidate_id"], "bundle_sha256": state["candidate"]["bundle_sha256"], "report_sha256": next(value for name, value in state["candidate"]["files"].items() if name.endswith("/research-report.md")), "clean": clean, "lead": job["receipt"], "specialists": {child["role"]: child["receipt"] for child in children}}
        state["reviews"].append(record)
        count = sum(item["clean"] and item["candidate_id"] == state["candidate_id"] for item in state["reviews"])
        if clean and count >= state["policy"]["clean_reviews_required"]:
            state["stage"] = "delivery"
            state["next_step"] = "finalize"
            state["active_role"] = "orchestrator"
            state["current_jobs"] = []
            return
        if state["round"] >= state["policy"]["max_rounds"]:
            state["status"] = "EXHAUSTED"
            state["stop_reason"] = "round cap reached before two clean full reviews"
            state["next_step"] = "terminal"
            return
        state["round"] += 1
        state["budgets"]["rounds_used"] = state["round"]
        if not clean:
            state["candidate_history"].append({"candidate_id": state["candidate_id"], "candidate": state["candidate"]})
            state["candidate_id"] = uuid.uuid4().hex
            state["candidate"] = None
        self.plan(state, "review" if clean else "generation")
        self.event(state, "DECISION", {"verdict": payload["verdict"], "clean_reviews": count, "next_round": state["round"]})

    def fail(self, revision, job_id, packet, reason):
        text(reason, "failure reason")
        def operation(state):
            job = state["jobs"].get(job_id)
            require(job is not None and job_id in state["current_jobs"] and job["status"] == "running", "failure requires current running task")
            observed(self.project, state, job, packet, {"failed", "cancelled"})
            require(all(packet[key] == job["attempts"][-1]["observation"][key] for key in ("session_id", "agent_id", "parent_agent_id", "task_id")), "failure task identity mismatch")
            require(not any(child["status"] == "running" for child in state["jobs"].values() if child["parent_job_id"] == job_id), "drain specialist tasks before failing a lead")
            job["attempts"][-1].update({"outcome": "failed", "finished_at": self.now().isoformat(), "reason": reason, "failure_observation": packet})
            job["active_attempt"] = None
            job["status"] = "pending"
            if len(job["attempts"]) >= state["policy"]["max_stage_attempts"]:
                state["status"] = "EXHAUSTED"
                state["stop_reason"] = "stage attempt budget exhausted"
            return {"failed": True}, "GATE_FAIL", {"stage_id": job_id, "reason": reason}
        return self.mutate(revision, operation)

    def control(self, revision, action):
        def operation(state):
            require(action in ("pause", "resume", "cancel"), "unknown control action")
            if action == "pause":
                require(state["status"] == "IN_PROGRESS" and not any(job["status"] == "running" for job in state["jobs"].values()), "pause requires a safe boundary with no running workers")
                state["status"] = "PAUSED"
            elif action == "resume":
                require(state["status"] == "PAUSED", "resume requires PAUSED")
                state["status"] = "IN_PROGRESS"
            else:
                state["status"] = "CANCELLED"
                state["stop_reason"] = "explicit cancellation; host must drain any remaining tasks"
                state["next_step"] = "terminal"
            return {"status": state["status"]}, action.upper(), {}
        return self.mutate(revision, operation)

    def recover(self, revision, packets):
        require(isinstance(packets, list), "recovery observations must be an array")
        with locked(self.root):
            state = self.read()
            require(type(revision) is int and revision == state["state_revision"], "stale expected revision")
            buckets = {name: [] for name in ("verified", "pending", "running", "missing", "inconsistent")}
            try:
                self.anchors(state, verify_artifacts=False)
            except QTError as error:
                buckets["inconsistent"].append({"anchor": str(error)})
            for name, entry in state["verified_artifacts"].items():
                try:
                    path = inside(self.project, name)
                    require(sha(path) == entry["sha256"], "hash mismatch")
                    buckets["verified"].append(name)
                except QTError as error:
                    buckets["inconsistent"].append({"path": name, "reason": str(error)})
            by_stage = {}
            for packet in packets:
                require(isinstance(packet, dict) and packet.get("stage_id") not in by_stage, "duplicate/invalid recovery observation")
                by_stage[packet["stage_id"]] = packet
            for job_id in state["current_jobs"]:
                job = state["jobs"][job_id]
                if job["status"] == "accepted":
                    continue
                if job["status"] == "pending":
                    buckets["pending"].append(job_id)
                    continue
                packet = by_stage.get(job_id)
                if packet is None:
                    buckets["inconsistent"].append({"stage_id": job_id, "reason": "running checkpoint task has no current host observation; inspect before retry"})
                    continue
                try:
                    observed(self.project, state, job, packet, {"running", "completed", "failed", "cancelled", "missing"})
                    require(packet["agent_id"] == job["attempts"][-1]["observation"]["agent_id"], "recovery task identity differs")
                    if packet["status"] == "running":
                        buckets["running"].append(job_id)
                    elif packet["status"] == "completed":
                        buckets["pending"].append(job_id)
                        job["attempts"][-1]["recovery_observation"] = packet
                        state["next_step"] = "accept_completed_return"
                    else:
                        buckets["missing"].append(job_id)
                except QTError as error:
                    buckets["inconsistent"].append({"stage_id": job_id, "reason": str(error)})
            self.repair_trace(state)
            if state["status"] in TERMINAL or buckets["inconsistent"]:
                return {"state": state, "buckets": buckets, "blocked": bool(buckets["inconsistent"]), "trace_repaired": True}
            for job_id in buckets["missing"]:
                job = state["jobs"][job_id]
                job["attempts"][-1].update({"outcome": "observed_missing", "finished_at": self.now().isoformat(), "recovery_observation": by_stage[job_id]})
                job["status"] = "pending"
                job["active_attempt"] = None
            self.budget(state)
            self.save(state, "RECOVER", buckets)
            return {"state": state, "buckets": buckets, "blocked": False, "trace_repaired": True}

    def finalize(self, revision):
        def operation(state):
            require(state["status"] == "IN_PROGRESS" and state["stage"] == "delivery", "finalize requires completed review coverage")
            frozen = inside(self.project, state["candidate"]["directory"] + "/bundle.json").parent
            verified = verify_bundle(frozen, state["inputs"]["config"]["path"], resolutions=state["candidate"]["resolutions"])
            require(verified["bundle_sha256"] == state["candidate"]["bundle_sha256"], "frozen candidate changed")
            manifest = delivery_manifest(state)
            destination = self.run_root(state) / "delivery-manifest.json"
            atomic(destination, manifest)
            require(load(destination) == manifest, "delivery manifest verification failed")
            state["delivery_manifest"] = self.record_file(state, destination, "manifest")
            output = self.project / "output" / state["run_id"]
            output.mkdir(parents=True, exist_ok=True)
            for name, expected in state["candidate"]["files"].items():
                source = inside(self.project, name)
                target = inside(self.project, relative(self.project, output) + "/" + source.name, must_exist=False)
                require(not target.exists() or sha(target) == expected, "delivery output conflicts with existing file")
                atomic_bytes(target, source.read_bytes())
                require(sha(target) == expected, "delivery output hash mismatch")
                self.record_file(state, target, "delivery")
            atomic(output / "delivery-manifest.json", manifest)
            self.record_file(state, output / "delivery-manifest.json", "delivery")
            state["output_directory"] = relative(self.project, output)
            state["status"] = "COMPLETED"
            state["workflow_status"] = "COMPLETED"
            state["research_conclusion"] = manifest["research_conclusion"]
            state["next_step"] = "terminal"
            return {"manifest": str(destination), "host_evidence": state["policy"]["host_evidence"]}, "DELIVER", {"manifest_sha256": sha(destination)}
        return self.mutate(revision, operation)

    def verify(self):
        state = self.read()
        self.anchors(state)
        require(state["status"] == "COMPLETED" and state["delivery_manifest"], "run is not completed")
        manifest = load(inside(self.project, state["delivery_manifest"]))
        require(manifest == delivery_manifest(state), "delivery manifest does not bind current verified evidence")
        bundle = inside(self.project, state["candidate"]["directory"] + "/bundle.json").parent
        verify_bundle(bundle, state["inputs"]["config"]["path"], resolutions=state["candidate"]["resolutions"])
        return {"verified": True, "run_id": state["run_id"], "package_version": state["package_version"], "host_evidence": state["policy"]["host_evidence"], "research_conclusion": manifest["research_conclusion"]}

    def update(self, revision, config_path, new_information, session, root_agent):
        info = Path(new_information)
        require(not info.is_symlink() and not info.is_junction(), "new information must not be redirected")
        info = info.resolve()
        require(info.is_file(), "new information must be an explicit existing file")
        state = self.read()
        require(type(revision) is int and state["state_revision"] == revision, "stale expected revision")
        self.verify()
        return self.initialize(config_path, session, root_agent, state["run_id"], {"path": str(info), "sha256": sha(info)}, expected_revision=revision)
