import ast
import io
import json
import subprocess
import tokenize
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    failures = []
    source_files = sorted(path for folder in (ROOT / "src", ROOT / "tests", ROOT / "plugin-src" / "qt") for path in folder.rglob("*.py"))
    for path in source_files:
        raw = path.read_bytes()
        tree = ast.parse(raw, filename=str(path))
        if any(token.type == tokenize.COMMENT for token in tokenize.tokenize(io.BytesIO(raw).readline)):
            failures.append(str(path.relative_to(ROOT)) + ": code comments")
        for node in ast.walk(tree):
            if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and ast.get_docstring(node):
                failures.append(str(path.relative_to(ROOT)) + ": explanatory docstring")
    checks = [
        ["git", "-C", str(ROOT), "diff", "--check"],
        ["git", "-C", str(ROOT), "fsck", "--full", "--no-reflogs"],
    ]
    extension = ROOT / ".github" / "extensions" / "tiltwise" / "extension.mjs"
    if extension.exists():
        checks.append(["node", "--check", str(extension)])
    for command in checks:
        result = subprocess.run(command, text=True, capture_output=True, check=False)
        if result.returncode:
            failures.append(" ".join(command[:2]) + ": " + result.stderr.strip())
    print(json.dumps({"python_files_checked": len(source_files), "checks": len(checks), "failures": failures}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
