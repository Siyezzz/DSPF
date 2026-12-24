import hashlib
from datetime import datetime, timedelta, timezone
from typing import Any


def now() -> datetime:
    return datetime.now(timezone.utc)


def policy(value: object) -> dict[str, int]:
    limits = {"task_wait_seconds": 86400, "total_elapsed_seconds": 604800, "maximum_task_attempts": 10}
    if not isinstance(value, dict) or set(value) != set(limits):
        raise ValueError("QT policy requires task_wait_seconds, total_elapsed_seconds and maximum_task_attempts")
    for name, maximum in limits.items():
        if type(value[name]) is not int or not 1 <= value[name] <= maximum:
            raise ValueError(f"QT {name} must be an integer from 1 to {maximum}")
    if value["task_wait_seconds"] > value["total_elapsed_seconds"]:
        raise ValueError("QT task wait cannot exceed total elapsed time")
    return dict(value)


def initialize(value: dict[str, int], parent: str) -> dict[str, Any]:
    started = now()
    return {
        "policy": policy(value), "parent_run_id": parent, "started_at": started.isoformat(),
        "deadline_at": (started + timedelta(seconds=value["total_elapsed_seconds"])).isoformat(),
        "attempts": {}, "active_attempt": None, "stop_reason": "",
    }


def reconcile(state: dict[str, Any]) -> str:
    if "qt" not in state or state["status"] in ("ready", "released", "cancelled", "blocked"):
        return ""
    runtime = state["qt"]
    active = runtime["active_attempt"]
    current = now()
    if current >= datetime.fromisoformat(runtime["deadline_at"]):
        if active:
            runtime["attempts"][active].update({"outcome": "total_deadline", "finished_at": current.isoformat()})
            runtime["active_attempt"] = None
        runtime["stop_reason"] = "total_elapsed_exhausted"
        state["status"] = "blocked"
        return runtime["stop_reason"]
    if active and current >= datetime.fromisoformat(runtime["attempts"][active]["deadline_at"]):
        runtime["attempts"][active].update({"outcome": "timed_out", "finished_at": current.isoformat()})
        runtime["active_attempt"] = None
        if count(state) >= runtime["policy"]["maximum_task_attempts"]:
            runtime["stop_reason"] = "task_attempts_exhausted"
            state["status"] = "blocked"
        return runtime["stop_reason"] or "task_timed_out"
    return ""


def count(state: dict[str, Any]) -> int:
    job_id = (state["pending"] or {}).get("job_id")
    return sum(item["job_id"] == job_id for item in state["qt"]["attempts"].values())


def begin(state: dict[str, Any], expected_revision: int, workflow_run_id: str = "") -> dict[str, Any]:
    runtime = state.get("qt")
    if runtime is None or state["status"] != "working" or not state["pending"]:
        raise ValueError("QT begin requires a working QT run with a saved pending job")
    if type(expected_revision) is not int or expected_revision != state["revision"]:
        raise ValueError("QT expected revision differs from authoritative state")
    active = runtime["active_attempt"]
    if active:
        if workflow_run_id and runtime["attempts"][active]["workflow_run_id"] != workflow_run_id:
            raise ValueError("active QT attempt belongs to another host workflow; resume its recorded identity")
        return runtime["attempts"][active]
    number = count(state) + 1
    if number > runtime["policy"]["maximum_task_attempts"]:
        raise ValueError("QT task attempt budget exhausted")
    started = now()
    job = state["pending"]
    identity = f'{state["run_id"]}:{job["job_id"]}:{number}:{state["revision"]}'
    attempt_id = hashlib.sha256(identity.encode()).hexdigest()[:24]
    attempt = {
        "attempt_id": attempt_id, "job_id": job["job_id"], "role": job["role"], "number": number,
        "started_at": started.isoformat(),
        "deadline_at": min(started + timedelta(seconds=runtime["policy"]["task_wait_seconds"]), datetime.fromisoformat(runtime["deadline_at"])).isoformat(),
        "expected_revision": state["revision"] + 1, "outcome": "running",
        "dispatch_label": f'{job["job_id"]}:{attempt_id}', "workflow_run_id": workflow_run_id,
    }
    runtime["attempts"][attempt_id] = attempt
    runtime["active_attempt"] = attempt_id
    return attempt


def receipt_error(state: dict[str, Any], receipt: dict[str, Any]) -> str:
    runtime = state.get("qt")
    if runtime is None:
        return ""
    active = runtime["active_attempt"]
    if not active or receipt.get("attempt_id") != active:
        return "QT receipt does not identify the current active attempt"
    attempt = runtime["attempts"][active]
    revision = receipt.get("expected_revision")
    if type(revision) is not int or revision != attempt["expected_revision"] or revision != state["revision"]:
        return "QT receipt expected revision differs from authoritative state"
    return ""


def finish(state: dict[str, Any], outcome: str, reason: str = "") -> None:
    runtime = state["qt"]
    attempt_id = runtime["active_attempt"]
    if not attempt_id:
        raise ValueError("QT run has no active attempt")
    runtime["attempts"][attempt_id].update({"outcome": outcome, "finished_at": now().isoformat(), "reason": reason})
    runtime["active_attempt"] = None
    if outcome != "accepted" and count(state) >= runtime["policy"]["maximum_task_attempts"]:
        runtime["stop_reason"] = "task_attempts_exhausted"
        state["status"] = "blocked"
