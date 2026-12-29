import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from runtime.common import QTError, atomic, require
from runtime.numerical import produce, verify_bundle
from scripts.demo import create


def run(project):
    project = Path(project).resolve()
    require(not project.exists() or not any(project.iterdir()), "demo project must be new or empty; existing research is preserved")
    copied = create(project)
    output = project / "calculation"
    produce(copied["config"], output)
    verified = verify_bundle(output, copied["config"])
    result = {"schema_version": 1, "execution": "offline-deterministic-demo", "verified": True, "synthetic": True, "model_calls": 0, "native_reviewed_delivery": False, "project": str(project), "configuration": "qt-config.json", "output": "calculation", "bundle_sha256": verified["bundle_sha256"], "research_conclusion": verified["research_conclusion"], "trial_count": len(verified["trials"]), "limitations": ["Invented input prices and volumes", "No model agents or independent model reviews executed", "No live orders, provider access or investment-performance claim"]}
    atomic(project / "demo-result.json", result)
    return result


def main():
    parser = argparse.ArgumentParser(description="Run and reproduce the synthetic QT numerical example offline; no model host or credentials needed")
    parser.add_argument("--project", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(run(args.project), indent=2))
        return 0
    except (QTError, OSError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
