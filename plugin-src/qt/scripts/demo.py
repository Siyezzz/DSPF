import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from runtime.common import QTError, atomic, atomic_bytes, load, require, sha


def create(project, host_evidence="kimi-native"):
    project = Path(project).resolve()
    project.mkdir(parents=True, exist_ok=True)
    require(not (project / "qt-config.json").exists() and not (project / "synthetic-bars.csv").exists() and not (project / "synthetic-provenance.json").exists(), "demo refuses to replace existing inputs")
    source = Path(__file__).resolve().parents[1] / "examples"
    atomic_bytes(project / "synthetic-bars.csv", (source / "synthetic-bars.csv").read_bytes())
    value = load(source / "synthetic-config.template.json")
    value["data"]["sha256"] = sha(project / "synthetic-bars.csv")
    value["policy"]["host_evidence"] = host_evidence
    atomic(project / "qt-config.json", value)
    atomic(project / "synthetic-provenance.json", {"kind": "independently-constructed-synthetic", "source": "qt/examples/synthetic-bars.csv", "sha256": value["data"]["sha256"], "period": "2023-01 through 2024-06", "units": "invented currency prices and share volume", "limitations": value["mandate"]["limitations"]})
    return {"project": str(project), "config": str(project / "qt-config.json"), "data_sha256": value["data"]["sha256"], "host_evidence": host_evidence}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Copy explicitly independent synthetic research inputs without replacing existing files")
    parser.add_argument("--project", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(create(args.project), indent=2))
    except (QTError, OSError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        raise SystemExit(2)
