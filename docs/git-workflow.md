# Git conventions

Run commands from this repository's root. Repository: <https://github.com/Siyezzz/DSPF>. Development and publication use `main`. Tiltwise is the company and product name; the repository remains DSPF. Preserve earlier commits and do not rewrite published history or force-push. Remove merged branches only when explicitly requested and after verifying that their complete history is reachable from the published `main`.

## Inspect before changing

```powershell
git status --short --branch
git branch --show-current
git diff --stat
```

Keep unrelated work intact. Fetch before an authorized publication and inspect movement:

```powershell
git fetch --prune origin
git log --oneline --left-right HEAD...origin/main
```

If the working tree is clean and the branch is only behind, use an explicit fast-forward:

```powershell
git merge --ff-only origin/main
```

Divergence requires inspection and normal conflict resolution. A failed fetch does not establish that the remote is unchanged. Use existing approved authentication; do not copy keys or tokens into the repository or documentation.

## Validate and review

Use the smallest existing checks that cover the change. Documentation changes need link, terminology, and whitespace review. Behavior changes also need focused regression and relevant integration checks. Distinguish a fresh execution from historical evidence in the [verification register](verification.md).

```powershell
python -m unittest discover -s tests -v
git diff --check
git diff
```

Inspect staged content for credentials, customer information, private notes, unintended input files, generated state, and unrelated changes. Ignore rules do not prove that files or history are safe. Public evidence, including any `runs/` examples, may contain deliberate sanitized synthetic examples or owner-approved factual numeric research extracts and derived briefs. Record provenance, visible declared assumptions and exact scope, and distinguish synthetic inputs, prepared replays and actual host executions. Export does not automatically authorize publication. This narrow approval does not establish a provider redistribution licence. Raw provider archives, unrelated private source and full private operating state remain excluded; never force-add ignored evidence merely to publish a result.

## Stage exact files and commit

Commit and push only when authorized for the current work. A documentation example does not override a task's publication restriction. Prefer explicit paths:

```powershell
git add -- README.md docs/company.md docs/workflow.md
git diff --cached --check
git diff --cached --stat
git diff --cached
```

Use a focused conventional message, such as `feat:`, `fix:`, `docs:`, `test:`, or `chore:`, describing the actual outcome. Preserve genuine development history. Assistant-created commits use the configured coauthor trailer unless the owner requests otherwise:

```powershell
git commit -m "docs: document Tiltwise research delivery" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

## Publish and verify

An authorized normal push uses an explicit destination:

```powershell
git push origin main
git rev-parse HEAD
git ls-remote --exit-code origin refs/heads/main
git status --short --branch
```

The remote object ID must equal the intended local commit before reporting successful publication. On rejection or network failure, retain the local work, fetch and inspect before retrying, and report publication as blocked. Do not infer remote equality from a stale tracking reference.

A review checkout that preserves the branch's development history uses:

```powershell
git clone --branch main git@github.com:Siyezzz/DSPF.git
```

## Delivery packages

A Git push and a portable research archive are separate deliverables. Package only authorized implementation source, synthetic examples or deliberately approved factual numeric research extracts, released briefs, manifests, and documented dependencies. Carry provenance, declared assumptions and exact scope with approved extracts. Exclude raw provider archives, unrelated private source, customer information, credentials, full private operating state, environments, and personal notes. Inspect extraction and perform the advertised offline checks before claiming portability. If a handover requires Git history, verify it separately; source archives do not automatically contain it, and raw local Git configuration can contain private machine settings.

The package command preserves the complete ancestry of HEAD, local branches, tags and remote-tracking references in a self-contained hidden `.git` directory. It constructs that history in a temporary Git database rather than copying the local object store: host checkpoint references, unrelated unreachable objects, reflogs, hooks, local configuration and fetch metadata are excluded. The original repository and its checkpoint objects remain unchanged. Packaging is local and does not contact the remote. Inspect the selected history for private content; selecting references is not a secret scanner. A private identity package uses the same boundary and adds its identity commit only to a temporary copy.
