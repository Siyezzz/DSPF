import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from runtime.common import QTError, load
from runtime.numerical import produce


def main():
    parser = argparse.ArgumentParser(description="Deterministic lagged monthly research; no broker integration")
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--resolutions", type=Path)
    args = parser.parse_args()
    try:
        resolutions = load(args.resolutions) if args.resolutions else []
        print(json.dumps(produce(args.config, args.output, resolutions=resolutions), indent=2))
    except (QTError, OSError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
