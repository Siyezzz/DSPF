import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from runtime.common import QTError, load, package_identity
from runtime.controller import Controller


def parser_for_cli():
    parser = argparse.ArgumentParser(description="QT deterministic research controller; host owns native delegation")
    parser.add_argument("--package", type=Path, default=Path(__file__).resolve().parents[1])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("version")
    for name in ("init", "start", "status", "next", "pending", "begin", "dispatch", "accept", "fail", "pause", "resume", "cancel", "recover", "finalize", "verify", "update"):
        command = sub.add_parser(name)
        command.add_argument("--project", type=Path, required=True)
        if name not in ("init", "start", "status", "next", "pending", "verify"):
            command.add_argument("--revision", type=int, required=True)
        if name in ("init", "start", "update"):
            command.add_argument("--config", type=Path, required=True)
            command.add_argument("--host-session", required=True)
            command.add_argument("--root-agent", required=True)
        if name in ("begin", "dispatch", "accept", "fail"):
            command.add_argument("--job", required=True)
            command.add_argument("--observation", type=Path, required=True)
        if name == "accept":
            command.add_argument("--result", type=Path, required=True)
        if name == "fail":
            command.add_argument("--reason", required=True)
        if name == "recover":
            command.add_argument("--observations", type=Path, required=True)
        if name == "update":
            command.add_argument("--new-information", type=Path, required=True)
    evo = sub.add_parser("evo")
    evo.add_argument("action", choices=("capture", "evaluate", "record", "review", "decision", "rollback", "repair-install", "status"))
    evo.add_argument("--home", type=Path, required=True)
    evo.add_argument("--plan", type=Path)
    evo.add_argument("--id")
    evo.add_argument("--packet", type=Path)
    evo.add_argument("--choice", choices=("adopt", "retain", "restore-old", "finish-new"))
    evo.add_argument("--owner")
    evo.add_argument("--reason")
    evo.add_argument("--version")
    evo.add_argument("--archive")
    return parser


def execute(args):
    if args.command == "version":
        return package_identity(args.package)
    if args.command == "evo":
        from runtime.evolution import Evolution
        engine = Evolution(args.home, args.package)
        if args.action == "capture":
            return engine.capture(args.plan)
        if args.action == "evaluate":
            return engine.evaluate(args.id)
        if args.action == "record":
            return engine.record(args.id, load(args.packet))
        if args.action == "review":
            return engine.review(args.id, load(args.packet))
        if args.action == "decision":
            return engine.decide(args.id, args.choice, args.owner, args.reason, args.version)
        if args.action == "rollback":
            return engine.rollback(args.archive, args.owner, args.reason)
        if args.action == "repair-install":
            return engine.repair_install(args.choice, args.owner, args.reason)
        return engine.status(args.id)
    controller = Controller(args.project, args.package)
    if args.command in ("init", "start"):
        return controller.initialize(args.config, args.host_session, args.root_agent)
    if args.command == "status":
        return controller.status()
    if args.command in ("next", "pending"):
        return {"jobs": controller.status()["eligible_jobs"]}
    if args.command in ("begin", "dispatch"):
        return controller.begin(args.revision, args.job, load(args.observation))
    if args.command == "accept":
        return controller.accept(args.revision, args.job, args.result, load(args.observation))
    if args.command == "fail":
        return controller.fail(args.revision, args.job, load(args.observation), args.reason)
    if args.command in ("pause", "resume", "cancel"):
        return controller.control(args.revision, args.command)
    if args.command == "recover":
        return controller.recover(args.revision, load(args.observations))
    if args.command == "finalize":
        return controller.finalize(args.revision)
    if args.command == "verify":
        return controller.verify()
    if args.command == "update":
        return controller.update(args.revision, args.config, args.new_information, args.host_session, args.root_agent)
    raise QTError("unknown command")


def main():
    args = parser_for_cli().parse_args()
    try:
        print(json.dumps(execute(args), indent=2, ensure_ascii=False))
        return 0
    except (QTError, OSError, TypeError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
