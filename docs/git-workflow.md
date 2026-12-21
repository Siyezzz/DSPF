# Development and GitHub workflow

## Repository and branch

The local project is a separate repository inside the course folder. The course folder itself is not a repository. Run these commands from the project root, not the parent folder or an earlier exercise.

- Remote: `origin`, using `git@github.com:Siyezzz/DSPF.git`.
- Dedicated development/publication branch: `final-project`.
- Existing remote branches `main` and `add-lecture-project-structure` are preserved.
- The prototype was initialized locally after HTTPS cloning failed. Its original history and the upstream scaffold have no common ancestor. Publishing a separate branch preserves both; it does not pretend the histories were merged or replace upstream `main`.
- Existing SSH authentication was verified as `Siyezzz`. GitHub's authentication probe exits 1 after a successful greeting because it offers no interactive shell. No new key or GitHub CLI login is needed for this SSH Git route.

Project-local configuration uses `push.default=simple` and `pull.ff=only`; it does not alter global Git identity or machine-wide authentication. The local SSH command requires the already trusted host key, batch authentication, and a bounded connection attempt. Credentials and local Git configuration are not project source.

## Before each change

Inspect current work and fetch remote movement:

```powershell
git status --short --branch
git fetch --prune origin
git branch --show-current
git log --oneline --left-right HEAD...origin/final-project
```

Check that the active branch is `final-project`. Preserve unrelated user edits. If the working tree is clean and the local branch is only behind, fast-forward explicitly:

```powershell
git merge --ff-only origin/final-project
```

If histories diverge or there are conflicting local edits, inspect and resolve them without rewriting published commits. Do not force-push, reset the project, merge unrelated histories by default, or publish to remote `main` accidentally. A failed fetch is not permission to assume the remote is unchanged.

## Validate and review

Run the smallest relevant existing checks. For a calculator behavior change, use the documented suite:

```powershell
python -m unittest discover -s tests -v
git diff --check
git diff
```

Documentation-only changes do not require rerunning unchanged financial tests. For the lecture audit, check exact page coverage, uniqueness, local links, and whitespace instead. Always distinguish a fresh execution from a previously recorded PASS.

Inspect the changed and staged files for credentials, private memory, unintended course materials, generated runtime state, and unrelated edits. Ignore rules are a convenience, not proof that the index or earlier history is safe. Do not print stored credentials or private keys while checking. The synthetic fixture and packet are deliberately tracked evidence; raw course PDFs and private session notes are not.

## Stage explicitly and commit

Stage the exact task files rather than `git add .` or `git add -A`. For a change limited to project overview and this convention, for example:

```powershell
git add -- README.md docs/git-workflow.md
git diff --cached --check
git diff --cached --stat
git diff --cached
```

Use a focused message with `feat:`, `fix:`, `docs:`, `test:`, or `chore:` followed by the concrete change. Commit meaningful verified work as it develops; do not invent milestones or amend old history to make the project appear different. Existing earlier messages remain unchanged.

```powershell
git commit -m "docs: clarify project setup and Git workflow" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

Every assistant-created commit includes that coauthor trailer unless the owner explicitly requests otherwise. A local commit succeeding does not mean publication succeeded.

## Push and verify

First publication sets the tracking branch:

```powershell
git push --set-upstream origin final-project
```

Subsequent task commits use an explicit destination:

```powershell
git push origin final-project
git rev-parse HEAD
git ls-remote --exit-code origin refs/heads/final-project
git status --short --branch
```

Verify that the returned remote object ID equals the local `HEAD`. Report the actual commit and branch, whether push succeeded, and whether the tree is clean. If push is rejected or the network fails, retain the local commit, report publication as blocked, fetch/inspect before any retry, and never substitute a force-push. After a rejected push, do not claim remote-head equality from a stale tracking reference.

For a new reviewable checkout of this branch:

```powershell
git clone --branch final-project git@github.com:Siyezzz/DSPF.git
```

Do not add `--depth`. A normal branch checkout includes that branch's full development history; the other remote branches remain separately discoverable. No fresh remote clone is claimed by the publication process unless it is actually performed.

## Submission boundary

Keep complete real local history and commit the final deliverables before creating the required archive. Include the actual hidden `.git` directory; neither GitHub Download ZIP nor `git archive` includes it. Exclude credentials, private notes, environments, and disposable state from both files and history. Verify the extracted archive and offline checks separately; a successful push is not a submission-package test.
