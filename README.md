# Tiltwise

**Portfolio research with numbers that can be traced, challenged, and reproduced.**

Tiltwise helps independent investment teams and advisers explain equity-style performance, portfolio tilts, benchmark differences, and the effect of declared scenarios. Its customer is the analyst preparing a recurring portfolio review: the useful output is a clear research brief with inspectable calculations and explicit limits.

The ambition is a repeatable research service, combining deterministic analytics with specialist interpretation and two independent critic roles across two clean review rounds. Tiltwise delivers research only. It has no mandate to place trades, rebalance accounts, or guarantee investment outcomes.

**Accepted research, 24 December 2026:** the corrected [September and October briefs](docs/evidence/released/README.md) passed substantive manager inspection and were released. Each complete private export reproduced 144 metrics, six accepted role returns and four clean reviews. [Execution and recovery provenance](docs/evidence/corrected-research.md) records twelve distinct peer contexts and preserved failures. The public selection contains inspectable reports and exact release records; full provider input and private operating traces are excluded.

## Native Kimi QT package

The independent [QT plugin source](plugin-src/qt/README.md) implements lagged monthly strategy research, Generator plus three specialists, fresh Critic teams with four specialists per round, deterministic bundle gates and checkpoint recovery. The native package and the earlier Copilot portfolio extension are separate implementations. Current controller acceptance uses constructed host observations. A real Kimi startup attempt on 29 December was blocked by sandbox configuration-watch permissions. A complete native reviewed delivery and model-backed evolution remain unverified. The synthetic strategy example establishes reproducible calculations only.

## Product and implementation status

| Capability | Delivery contract | Evidence status |
| --- | --- | --- |
| Monthly style comparison | Six size/book-to-market series; high-minus-low spreads and their monthly changes | Existing standard-library calculator; historical verification is retained |
| Broader portfolio diagnostics | One-, three- and twelve-month returns, supplied six-sleeve exposures, benchmark differences, historical risk and declared scenarios | 51 Python tests and the latest eight Node contract tests passed, with the final focused evolution regressions rerun; the earlier extracted checkout passed its then-current 38 tests; independent real-source numerical checks and both released exports passed |
| Reviewed research | Analyst, writer, evidence critic and controls critic, with two clean review rounds | Two corrected monthly cases released after owner inspection; defective originals and their missed-review failure remain preserved |
| Recurring operations | Durable cases, bounded revisions, recovery, exact-candidate release and portable history | Actual pause/resume and interrupted-output repairs; fault/rejection/budget regressions; extracted full-history archive verified |
| QT controller and evolution | Persisted attempts, deadlines, cancellation, linked updates, preregistered comparisons and verified package rollback | Constructed controller tests cover adoption, retention, interrupted installation and old/new run version binding; current evolution supports skill/profile changes and makes no model-improvement claim |
| Host integration | Six role definitions, five reusable skills and a Copilot SDK extension with `/qt:start`, `/qt:evo` and six tools | Native registration/status and one actual analyst return verified; the delivery stopped at the writer after a host timeout, without a candidate or reviews; constructed-host tests cover dispatch, recovery and terminal reconciliation |

The [verification register](docs/verification.md) records commands, artifact identities and limits. These results establish a prototype research workflow, not live investment performance or general reliability.

## Run QT offline

The [self-contained QT example](plugin-src/qt/README.md#run-the-offline-example) runs numerical production and exact reproduction without a model host, credentials, network or sandbox configuration. Use a new directory.

```powershell
$client = Join-Path $env:TEMP ('qt-demo-' + [guid]::NewGuid())
py -3.14 -B .\plugin-src\qt\scripts\run_demo.py --project $client
```

A successful run saves `demo-result.json` with `verified` set to true and the synthetic report under `calculation/`. It makes zero model calls. The native agent workflow has separate acceptance requirements and remains unverified in the current restricted environment.

## Start here

The financial core and controller use only Python's standard library; no pip packages are required. Verified environment: Python 3.14.3, Node 24.15.0 and Git on Windows. Other versions and systems are unverified. Git is required for history/packaging checks; Node is required by the repository verifier's extension syntax check. Fresh model work also needs a configured Copilot host. Provider acquisition needs network access.

The [QT command guide](docs/workflow.md#copilot-commands-and-tools) documents the Copilot port, JSON command arguments, interpreter selection, restart/recovery, evaluation and rollback. Use `node --test tests\qt_extension.test.mjs` with `TILTWISE_PYTHON` set to a verified executable to run the constructed-host integration check. Open the actual repository root for normal project-extension discovery. Native registration, status I/O and an accepted analyst return passed there; the [actual delivery failure](docs/verification.md#actual-native-delivery) remains unresolved, so a complete native reviewed delivery is not claimed.

Start offline from the extracted repository root. On Windows with multiple Python installations, use `py -3.14` in place of `python` to select the validated runtime:

```powershell
python -m unittest discover -s tests -v
python .\src\verify_repository.py
python .\src\style_snapshot.py .\tests\fixtures\portfolios.csv 2020-02
```

Open the [September reading view](docs/evidence/released/2026-09/reading.html) and [October reading view](docs/evidence/released/2026-10/reading.html) directly in a browser. Each contains the full 144-entry derived registry, source/units/assumptions and accepted claims. Both passed bounded layout checks at desktop and mobile widths. The included fixture and [saved synthetic packet](examples/synthetic-2020-02.json) support deterministic review; they are not observed investment performance.

To create a new observed-source case:

```powershell
python .\src\acquire.py .\.tiltwise\sources\current
python .\src\tiltwise.py intake .\examples\mandate.json
```

Acquisition needs network access and a destination that does not already exist. Preserve existing snapshots; for a later acquisition use a new private destination and update the request's source path and month. The supplied mandate uses observed provider returns with an explicitly assumed house allocation, benchmark and scenarios. It does not represent client holdings. Intake returns the run reference used for the remaining steps:

```powershell
python .\src\tiltwise.py intake REQUEST.json
python .\src\tiltwise.py status RUN
python .\src\tiltwise.py next RUN
python .\src\tiltwise.py accept RUN RECEIPT.json
python .\src\tiltwise.py resume RUN
python .\src\tiltwise.py release RUN --owner NAME
python .\src\tiltwise.py export RUN DEST
python .\src\tiltwise.py package --output ZIP
```

`REQUEST.json`, `RECEIPT.json`, `RUN`, `NAME`, `DEST`, and `ZIP` are placeholders. A request declares the source path relative to the request file, month, units (`percent`, `decimal`, or `source`), provenance, six-sleeve portfolio and benchmark weights, horizons, scenarios, and customer/title. See the [workflow guide](docs/workflow.md) for the request fields, reusable skills, handoffs, reviews, and recovery rules. Model-backed work uses the host's configured access; credentials do not belong in request or run files.

`RUN` must be the complete run-directory path returned by intake. The [manual host recipe](docs/workflow.md#manual-host-io-recipe) records the route used for historical genuine delegation and receipt capture. Separate peers read saved full jobs; their available tools are limited by instructions, not a sandbox. Native registration and one analyst return now pass in a repository-root session. A complete native delivery, resume/memoization behavior and enforced tool isolation remain unverified. Controller persistence, recovery and acceptance are separate Python responsibilities.

After release and export, verify an existing delivery offline from the repository root:

```powershell
python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD
```

`YYYY-MM-DD` is a placeholder for a complete export directory. The verifier reproduces the source/request/evidence result and checks required files, release/candidate/reproduction identities, four clean reviews, receipts and jobs. Receipt identities still require actual host corroboration; internal consistency cannot attest execution or usefulness. The public report selection intentionally lacks full source and private trace and cannot be passed to this command as a complete export.

The [schema experiment](docs/evidence/focus-range-v1/README.md) supported aligning the analyst's dispatched schema with its existing 1–30-entry gate. All four held-out baseline/proposed outputs passed; no reliability or performance gain was shown. The separate semantic writer failure required corrected unit limitations, fresh roles/reviews and substantive owner inspection, documented in the execution record.

## Operating data and assumptions

Tiltwise uses the Kenneth R. French Data Library's [six size/book-to-market portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), specifically value-weighted monthly returns in percent. The acquired 2026-12-21 snapshot covers July 1926 through October 2026. The acquisition tool retains the raw archive, normalized CSV, and provenance manifest privately under `.tiltwise\sources\current\`; raw provider files are not republished.

[The house mandate](examples/mandate.json) supplies six-sleeve allocation weights and declared stress shocks. Those are approved analytical assumptions, distinct from observed market returns. Provider missing-value tokens `-99.99` and `-999` must be rejected. The [verification register](docs/verification.md) records snapshot identities, completed numeric/input checks and remaining delivery checks.

## Read the results responsibly

Each material claim must identify its evidence, observation period, units, and assumptions. For the original monthly comparison, a positive high-minus-low spread means high book-to-market outperformed low book-to-market within that size group. An improving spread can still be negative. Book-to-market groups are style proxies, not estimates of fair value; these spreads do not replicate a published factor portfolio.

Declared `percent` or `decimal` units permit compounding, wealth-based risk and scenarios under that assumption and with adequate history. Normalized bytes do not independently verify the declaration. Read `units`, `metrics` and `unavailable` together; a source-unit caveat does not block metrics already computed under declared units. Distinct `source` mode preserves unknown units and blocks compounding, wealth-based risk and scenarios. Portfolio and benchmark each require exactly six explicit sleeve weights summing to one; arbitrary holdings classification is outside this version. Each allocation rebalances to its own specified fixed weights monthly. Scenarios are conditional calculations, not forecasts. Observation dates alone do not establish when data became available.

Runtime state belongs in the private `.tiltwise\runs\` directory and is not tracked. `export RUN DEST` selects delivery artifacts for inspection, not automatic publication. Deliberately selected factual numeric research extracts and derived briefs may be published with owner approval, provenance, visible declared assumptions and exact scope; public examples identify synthetic inputs, prepared replays or actual host executions. This approval does not establish a provider redistribution licence. Raw provider archives, unrelated private source, customer information, credentials and personal notes stay private.

## Repository guide

- [Company and customer](docs/company.md): usefulness, analytical ambition, delivery and mandate.
- [Workflow and role contracts](docs/workflow.md): annotated architecture, tools, skills, evidence and permissions.
- [Build contract](docs/plans/task.md): implementation boundaries and acceptance milestones.
- [Verification register](docs/verification.md): current checks and unverified claims.
- [Engineering applicability and evidence](docs/lecture-application-audit.md): design decisions and required proof.
- [Legacy foundation record](docs/legacy-foundation-2026-12-21.md): dated predecessor evidence, retained without claiming fresh execution.
- [Git conventions](docs/git-workflow.md): focused review and publication on `main`.
- [Analytics](src/analytics.py), [controller and renderer](src/tiltwise.py), [acquisition](src/acquire.py), [offline export verifier](src/verify_delivery.py), and [repository checks](src/verify_repository.py).
- [Agent roles](.github/agents), [reusable skills](.github/skills), [workflow extension](.github/extensions/tiltwise/extension.mjs), and [company policy](company.json).
- [Original calculation](src/style_snapshot.py), [tests](tests/test_style_snapshot.py), and [synthetic input](tests/fixtures/portfolios.csv).

Repository: <https://github.com/Siyezzz/DSPF>, branch `main`. Tiltwise is the company and product name; DSPF is the repository name. Existing history is preserved. Packaging requires a clean committed tree and a new ZIP path outside the repository. It retains complete HEAD/branch/tag/remote-tracking history in hidden `.git` while excluding host checkpoints, local configuration and private runtime. The [verified extraction](docs/verification.md#verified-company-archive-24-december) distinguishes included evidence from external private exports. Publication and packaging are separate checks.
