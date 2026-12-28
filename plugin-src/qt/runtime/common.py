import hashlib
import json
import os
import re
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path


class QTError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise QTError(message)


def text(value, name):
    require(isinstance(value, str) and bool(value.strip()), f"{name} must be nonempty text")
    return value


def integer(value, name, minimum=1, maximum=1000000):
    require(type(value) is int and minimum <= value <= maximum, f"{name} must be an integer in [{minimum}, {maximum}]")
    return value


def keys(value, expected, name):
    require(isinstance(value, dict) and set(value) == set(expected), f"{name} requires exactly {', '.join(sorted(expected))}")


def identifier(value, name="identifier"):
    require(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", value), f"invalid {name}")
    return value


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, f"duplicate JSON key: {key}")
            result[key] = value
        return result
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=pairs, parse_constant=lambda x: (_ for _ in ()).throw(QTError(f"nonfinite JSON: {x}")))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise QTError(f"cannot read JSON {path}: {error}") from error


def atomic_bytes(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    stage = path.with_name(path.name + ".writing-" + uuid.uuid4().hex)
    try:
        with stage.open("xb") as stream:
            stream.write(value)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(stage, path)
    finally:
        if stage.exists():
            stage.unlink()


def atomic(path, value):
    atomic_bytes(path, canonical(value))


def utcnow():
    return datetime.now(timezone.utc).isoformat()


def timestamp(value):
    text(value, "timestamp")
    try:
        result = datetime.fromisoformat(value)
    except ValueError as error:
        raise QTError(f"invalid timestamp: {value}") from error
    require(result.tzinfo is not None, "timestamp requires a timezone")
    return result.astimezone(timezone.utc)


def inside(root, relative, must_exist=True):
    root = Path(root).resolve()
    text(relative, "relative path")
    parts = relative.replace("\\", "/").split("/")
    require(not Path(relative).is_absolute() and not any(x in ("", ".", "..") or ":" in x for x in parts), "unsafe relative path")
    path = root.joinpath(*parts)
    for item in [path, *path.parents]:
        if item == root:
            break
        require(not item.is_symlink() and not item.is_junction(), "redirected paths are forbidden")
    require(path.resolve().is_relative_to(root), "path escapes root")
    if must_exist:
        require(path.is_file(), f"missing regular file: {relative}")
    return path


def relative(root, path):
    return str(Path(path).resolve().relative_to(Path(root).resolve())).replace("\\", "/")


@contextmanager
def locked(root, name="controller.lock"):
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    path = root / name
    token = uuid.uuid4().hex
    try:
        descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError as error:
        raise QTError(f"writer lock exists: {path}; inspect the recorded PID, never auto-steal") from error
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(canonical({"pid": os.getpid(), "token": token, "created_at": utcnow()}))
            stream.flush()
            os.fsync(stream.fileno())
        yield
    finally:
        if path.exists() and load(path).get("token") == token:
            path.unlink()


def package_identity(root):
    root = Path(root).resolve()
    require(not (root.parent / (root.name + ".install-guard.json")).exists(), "package install interrupted; restore or finish the guarded installation")
    manifest = load(root / "kimi.plugin.json")
    require(manifest.get("name") == "qt" and re.fullmatch(r"\d+\.\d+\.\d+", manifest.get("version", "")), "invalid qt package manifest")
    files = {}
    for path in sorted(root.rglob("*")):
        name = relative(root, path)
        parts = name.split("/")
        if any(part in ("__pycache__", ".pytest_cache", ".qt", ".git") for part in parts) or path.suffix == ".pyc" or ".writing-" in path.name:
            continue
        require(not path.is_symlink() and not path.is_junction(), "package cannot contain redirected paths")
        if path.is_file():
            files[name] = sha(path)
    require(files and "scripts/qt.py" in files and "runtime/controller.py" in files, "incomplete QT package")
    return {"version": manifest["version"], "sha256": digest(files), "files": files}
