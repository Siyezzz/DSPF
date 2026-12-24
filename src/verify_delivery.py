import argparse
import hashlib
import json
import sys
from pathlib import Path

from analytics import analyze
from tiltwise import digest, load, validate_output


def verify(directory: Path) -> dict[str, object]:
    manifest = load(directory / "manifest.json")
    required_files = {"brief.html", "brief.md", "evidence.json", "reviews.json"}
    if set(manifest["files"]) != required_files:
        raise ValueError("release manifest must contain exactly the required delivery files")
    for name, expected in manifest["files"].items():
        if Path(name).name != name:
            raise ValueError("delivery manifest filenames must be direct children")
        if hashlib.sha256((directory / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"released file changed: {name}")
    evidence = load(directory / "evidence.json")
    if digest(evidence) != manifest["evidence_sha256"]:
        raise ValueError("evidence digest does not match release")
    request = load(directory / "request.json")
    reproduced = analyze(request, directory / "source.csv")
    if reproduced != evidence:
        raise ValueError("recomputed financial evidence differs from the release")
    trace = load(directory / "agent-trace.json")
    state = trace["state"]
    if state["status"] != "released" or state["release_manifest"] != manifest:
        raise ValueError("trace does not identify this released manifest")
    if state["run_id"] != manifest["run_id"] or state["candidate_sha256"] != manifest["candidate_sha256"]:
        raise ValueError("trace run or candidate identity differs from release")
    if state["evidence_sha256"] != digest(evidence) or state["request_sha256"] != digest(request):
        raise ValueError("trace request or evidence binding differs")
    reproduction = load(directory / "reproduction.json")
    if reproduction["source_sha256"] != evidence["source"]["sha256"] or reproduction["operating_version"] != state["operating_version"]:
        raise ValueError("reproduction source or operating version differs from release")
    jobs = {job["job_id"]: job for job in trace["jobs"]}
    receipts = {receipt["job_id"]: receipt for receipt in trace["returns"]}
    if len(jobs) != len(trace["jobs"]) or len(receipts) != len(trace["returns"]):
        raise ValueError("trace contains duplicate job identifiers")
    if set(receipts) != set(state["receipts"]) or set(jobs) != set(receipts):
        raise ValueError("trace contains incomplete dispatch or receipt history")
    candidates = []
    for job_id, receipt in receipts.items():
        if digest(receipt) != state["receipts"][job_id]:
            raise ValueError("accepted receipt digest differs from trace")
        job = jobs[job_id]
        for key in ("run_id", "job_id", "role", "evidence_sha256", "candidate_sha256"):
            if receipt[key] != job[key]:
                raise ValueError("receipt does not match dispatched identity")
        if receipt["run_id"] != manifest["run_id"] or receipt["evidence_sha256"] != digest(evidence):
            raise ValueError("dispatch does not refer to released evidence")
        attempt = state.get("qt", {}).get("attempts", {}).get(receipt.get("attempt_id"))
        label = attempt["dispatch_label"] if attempt else job_id
        if "qt" in state and (not attempt or attempt["outcome"] != "accepted" or attempt["job_id"] != job_id or receipt.get("expected_revision") != attempt["expected_revision"]):
            raise ValueError("QT trace does not bind the accepted attempt and revision")
        if receipt["host"]["agent_label"] != label or not receipt["host"]["workflow_run_id"] or (attempt and attempt["workflow_run_id"] and attempt["workflow_run_id"] != receipt["host"]["workflow_run_id"]):
            raise ValueError("host provenance is missing")
        validate_output(receipt["role"], receipt["output"], evidence)
        if receipt["role"] == "writer" and digest(receipt["output"]) == manifest["candidate_sha256"]:
            candidates.append(receipt["output"])
    if not candidates:
        raise ValueError("trace omits the released writer candidate")
    reviews = load(directory / "reviews.json")
    if reviews != state["reviews"]:
        raise ValueError("review register differs from accepted state")
    expected = {(role, round_number) for role in ("evidence-critic", "controls-critic") for round_number in (1, 2)}
    actual = set()
    for review in reviews:
        receipt = receipts[review["job_id"]]
        if review["candidate_sha256"] != manifest["candidate_sha256"] or receipt["candidate_sha256"] != manifest["candidate_sha256"]:
            raise ValueError("review is bound to another candidate")
        if receipt["output"] != {key: review[key] for key in ("verdict", "findings")} or receipt["role"] != review["role"]:
            raise ValueError("review differs from actual return")
        if review["verdict"] != "pass" or review["findings"]:
            raise ValueError("release includes an unresolved review")
        actual.add((review["role"], review["round"]))
    if actual != expected or len(reviews) != len(expected):
        raise ValueError("release requires exactly two clean independent review rounds")
    return {
        "run_id": manifest["run_id"], "month": evidence["month"],
        "metrics_reproduced": len(evidence["metrics"]), "accepted_agent_returns": len(receipts),
        "clean_reviews": len(reviews), "candidate_sha256": manifest["candidate_sha256"],
        "provenance_limit": "Receipt host identifiers require comparison with the actual host transcript; hashes are integrity checks, not host attestations",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Reproduce and verify a standalone Tiltwise delivery offline")
    parser.add_argument("delivery", type=Path)
    args = parser.parse_args()
    try:
        result = verify(args.delivery)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        raise SystemExit(2) from exc
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
