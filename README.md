# Tiltwise

**Evidence-linked portfolio research for recurring investment reviews.**

Project repository: <https://github.com/Siyezzz/DSPF>

Tiltwise is a research prototype for independent investment teams and portfolio advisers. It turns supplied equity-style portfolio and benchmark data into a concise review of performance, allocation, risk and declared scenarios. Deterministic Python calculations keep financial numbers reproducible. Separate analyst, writer and critic roles interpret and challenge the evidence. An accountable owner decides whether a reviewed report is released.

The name combines “tilt”, a portfolio’s exposure toward investment styles such as size or value, with “wise”, reflecting careful, evidence-based judgment.

## What an analyst can do

Provide returns for the six size/book-to-market styles, explicit portfolio and benchmark weights, a research period and any scenario assumptions. Tiltwise calculates supported comparisons and identifies missing or incompatible evidence. The analyst receives a brief with source attribution, observation periods, units, assumptions and review records.

The service is research-only. It does not classify arbitrary security holdings, place trades, or promise investment results. Scenario results are conditional sensitivities. Synthetic examples demonstrate software behavior and are not market performance.

## See the delivered reports

- Open the accepted [September 2026 report](docs/evidence/released/2026-09/reading.html) and [October 2026 report](docs/evidence/released/2026-10/reading.html).
- For the separate QT strategy experiment, read the [synthetic research report](docs/evidence/qt/research-report.md) and [reproduce its 11 trials and check the five saved files](docs/evidence/qt/README.md). The small, invented sample supports a software check only.
- Review each report’s [source, release and review records](docs/evidence/released/README.md). The complete private exports were independently reproduced and checked before release. Public files contain selected derived reports and records, while raw provider data and private execution traces remain excluded.
- Read the [company and customer description](docs/company.md) and the [submission guide](docs/submission.md) for the product’s scope and deliverable map.

## Run the offline example

The verified environment is Windows with Python 3.14, Node.js 24.15 or newer and Git. Python calculations use the standard library. No pip installation is required. Node checks the optional extension syntax. The offline example needs no API key, model service, network access or sandbox configuration.

From the repository root in PowerShell run the following commands. Each demo uses a new directory and preserves existing inputs.

```powershell
$client = Join-Path $env:TEMP ('tiltwise-demo-' + [guid]::NewGuid())
py -3.14 -B .\plugin-src\qt\scripts\run_demo.py --project $client
py -3.14 -B .\src\style_snapshot.py .\tests\fixtures\portfolios.csv 2020-02
```

The first command produces and reproduces eleven synthetic strategy trials, saves `demo-result.json` with `verified` set to true and writes `calculation/research-report.md`. It demonstrates the independent numerical engine with zero model calls. The second command demonstrates the original portfolio-style calculator using the supplied synthetic fixture. Synthetic results do not represent observed investment performance.

## How the review is produced

The [annotated workflow](docs/workflow.md#annotated-workflow) shows the analyst, writer, evidence critic, controls critic, operations role and improvement evaluator, including their handoffs and permissions. The repository includes their [agent prompts](.github/agents) and five [reusable skills](.github/skills).

Python calculates financial metrics, validates evidence identities, freezes report candidates, enforces two clean rounds of both critics and saves recoverable workflow state. Models interpret and challenge the calculated evidence. An owner approves release of the exact reviewed candidate. The [execution record](docs/evidence/corrected-research.md) documents how the accepted reports were produced, corrected and recovered.

Fresh model-assisted work requires a configured host and credentials held in that host’s local configuration. The [manual operating recipe](docs/workflow.md#manual-host-io-recipe) describes the demonstrated route. The accepted reports and offline examples can be inspected without model access.

## Verification

Run the following checks from the repository root.

```powershell
py -3.14 -B -m unittest discover -s tests -v
py -3.14 -B .\plugin-src\qt\scripts\check.py
py -3.14 -B .\src\verify_repository.py
```

The [verification register](docs/verification.md) records actual commands, results and their scope. Tests cover deterministic finance, invalid inputs, exact-candidate review, updates, recovery, portable packaging and private identity insertion. The numerical suite additionally covers costs, lots, cash conservation, execution lag and repeatability. Synthetic tests and historical model execution establish different facts.

## Inputs and research assumptions

The portfolio service uses the Kenneth R. French Data Library's [six size/book-to-market portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html). The accepted reports identify the source, observation periods and declared percent units. The [house mandate](examples/mandate.json) supplies hypothetical allocations, a benchmark and conditional scenario shocks. Raw provider archives remain private. Selected derived reports retain attribution and analytical assumptions.

The prototype accepts six explicit sleeve weights summing to one. Returns, exposures, historical volatility, drawdown and scenarios are calculated deterministically. Scenarios are conditional sensitivities. The portfolio reports exclude transaction costs, taxes and implementation constraints. Source mode with unknown units blocks unit-dependent calculations. The standalone synthetic strategy engine models its separately declared costs and simulated calendar. Neither service places trades or promises investment results.

## Repository map

| Start here for | Location |
| --- | --- |
| Company, customer and product scope | [Company brief](docs/company.md), [company policy](company.json) |
| Team roles, permissions and handoffs | [Workflow guide](docs/workflow.md), [agent prompts](.github/agents), [skills](.github/skills) |
| Financial calculations and research inputs | [Analytics](src/analytics.py), [style calculator](src/style_snapshot.py), [acquisition](src/acquire.py), [example mandate](examples/mandate.json) |
| Workflow controller and report verification | [Controller](src/tiltwise.py), [delivery verifier](src/verify_delivery.py) |
| Accepted reports and improvement evidence | [Released reports](docs/evidence/released/README.md), [schema experiment](docs/evidence/focus-range-v1/README.md), [execution record](docs/evidence/corrected-research.md) |
| Tests, verification and course mapping | [Verification register](docs/verification.md), [test suites](tests), [submission guide](docs/submission.md) |
| QT quantitative research component | [QT overview](plugin-src/qt/README.md) |

## Packaging

Commit final changes before packaging. The [package command](src/tiltwise.py) creates an archive from the tracked project and includes complete selected Git ancestry in a hidden `.git` directory. It excludes local credentials, configuration, runtime state and host checkpoint refs. The private identity option creates a temporary submission commit without publishing identity or changing public history. The final private archive is named `studentID-aic.zip` using the confirmed student ID. GitHub Download ZIP and `git archive` omit Git history and do not satisfy the submission requirement.

The deleted file-by-file guide exists in an earlier published commit. Any archive retaining complete Git history also retains that historical version inside `.git`, while the current branch and working files exclude it. No history rewrite was made. Consequently, the complete-history archive cannot also guarantee that the guide is absent from every historical object.
