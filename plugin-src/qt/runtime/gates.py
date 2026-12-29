from pathlib import Path

from .common import digest, identifier, inside, keys, load, require, sha, text


GENERATOR_ROLES = ("qt-data", "qt-features", "qt-backtest")
CRITIC_ROLES = ("qt-data-evidence", "qt-robustness", "qt-execution", "qt-risk-controls")


def observed(project, state, job, packet, allowed_status):
    keys(packet, {"schema_version", "source", "session_id", "agent_id", "task_id", "parent_agent_id", "role", "request_id", "candidate_id", "stage_id", "status", "transcript"}, "host observation")
    require(packet["schema_version"] == 1 and packet["source"] == state["policy"]["host_evidence"], "host evidence class mismatch")
    require(packet["status"] in allowed_status, "host task status does not authorize this transition")
    require(packet["session_id"] == state["host_session_id"], "host session mismatch")
    for field in ("agent_id", "parent_agent_id"):
        text(packet[field], field)
    require(packet["task_id"] is None or isinstance(packet["task_id"], str) and packet["task_id"].strip(), "task_id must be the observed native task ID or null for foreground")
    for field in ("role", "request_id", "candidate_id", "stage_id"):
        require(packet[field] == job[field], f"host observation {field} mismatch")
    parent = state["root_agent_id"]
    if job["parent_job_id"]:
        parent_job = state["jobs"][job["parent_job_id"]]
        require(parent_job["status"] == "running" and parent_job["active_attempt"], "specialist requires a currently running native lead")
        parent = parent_job["attempts"][-1]["observation"]["agent_id"]
    require(packet["parent_agent_id"] == parent and packet["agent_id"] != parent, "host parent-child identity mismatch")
    keys(packet["transcript"], {"path", "sha256"}, "host transcript link")
    transcript = inside(project, packet["transcript"]["path"])
    require(sha(transcript) == packet["transcript"]["sha256"], "host transcript SHA-256 mismatch")
    if packet["source"] == "constructed-test":
        evidence = load(transcript)
        require(evidence == {"schema_version": 1, "observation": {key: value for key, value in packet.items() if key != "transcript"}}, "constructed evidence does not corroborate observation")
    else:
        from .host import corroborate
        corroborate(transcript, packet)
    return packet


def envelope(state, job, result):
    keys(result, {"request_id", "candidate_id", "role", "round", "stage_id", "attempt_id", "package_version", "artifacts", "payload"}, "worker result")
    for field in ("request_id", "candidate_id", "role", "round", "stage_id"):
        require(result[field] == job[field], f"worker {field} mismatch")
    require(result["package_version"] == state["package_version"], "worker package version mismatch")
    require(result["attempt_id"] == job["active_attempt"], "worker attempt ID mismatch")
    require(isinstance(result["artifacts"], list) and result["artifacts"], "worker must provide concrete artifact evidence")


def artifacts(project, state, job, result):
    found = {}
    prefix = f".qt/work/{job['candidate_id']}/{job['stage_id']}/"
    for artifact in result["artifacts"]:
        keys(artifact, {"path", "sha256"}, "worker artifact")
        path = artifact["path"].replace("\\", "/")
        require(path.startswith(prefix), "worker artifact violates its role-scoped write path")
        require(path not in found, "duplicate artifact path")
        source = inside(project, path)
        require(sha(source) == artifact["sha256"], "worker artifact hash mismatch")
        found[path] = artifact["sha256"]
    return found


def review(payload, frozen_files):
    keys(payload, {"verdict", "findings", "summary"}, "review payload")
    require(payload["verdict"] in ("ACCEPT", "REVISE"), "review verdict must be ACCEPT or REVISE")
    text(payload["summary"], "review summary")
    require(isinstance(payload["findings"], list), "review findings must be a list")
    ids = set()
    for finding in payload["findings"]:
        keys(finding, {"id", "severity", "artifact", "detail"}, "finding")
        identifier(finding["id"], "finding ID")
        require(finding["id"] not in ids, "duplicate finding ID")
        ids.add(finding["id"])
        require(finding["severity"] in ("BLOCKING", "MAJOR", "MINOR"), "unknown finding severity")
        require(finding["artifact"] in frozen_files, "finding must reference an exact frozen candidate file")
        text(finding["detail"], "finding detail")
    require(payload["verdict"] != "ACCEPT" or not any(item["severity"] in ("BLOCKING", "MAJOR") for item in payload["findings"]), "ACCEPT cannot contain unresolved blocking/major findings")
    return payload


def merge_reports(lead, specialists):
    expected = {}
    for payload in specialists:
        for finding in payload["findings"]:
            if finding["id"] in expected:
                require(expected[finding["id"]] == finding, "conflicting specialist finding IDs")
            expected[finding["id"]] = finding
    actual = {item["id"]: item for item in lead["findings"]}
    require(all(actual.get(key) == item for key, item in expected.items()), "Critic lead omitted or altered a specialist finding")
    require(lead["verdict"] != "ACCEPT" or all(item["verdict"] == "ACCEPT" for item in specialists), "Critic lead cannot overrule a specialist REVISE")


def delivery_manifest(state):
    require(state["candidate"] is not None, "no frozen candidate")
    reviews = [item for item in state["reviews"] if item["candidate_id"] == state["candidate_id"]]
    clean = [item for item in reviews if item["clean"]]
    require(len(clean) >= state["policy"]["clean_reviews_required"], "two clean full reviews on the exact candidate are required")
    require(not any(item["severity"] in ("BLOCKING", "MAJOR") for item in state["open_findings"]), "unresolved delivery findings")
    require(all(set(item["specialists"]) == set(CRITIC_ROLES) for item in clean), "incomplete specialist review coverage")
    return {"schema_version": 1, "case_id": state["case_id"], "run_id": state["run_id"], "candidate_id": state["candidate_id"], "package_version": state["package_version"], "input_manifest_hash": state["input_manifest_hash"], "configuration_sha256": state["inputs"]["config"]["sha256"], "files": state["candidate"]["files"], "bundle_sha256": state["candidate"]["bundle_sha256"], "trial_history_sha256": digest(state["trials"]), "reviews": clean, "review_artifacts": {name: value for name, value in state["verified_artifacts"].items() if value["kind"] in ("review", "result", "host", "transcript")}, "workflow_status": "COMPLETED", "research_conclusion": state["candidate"]["research_conclusion"], "host_evidence": state["policy"]["host_evidence"], "live_orders": False}
