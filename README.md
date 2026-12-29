# Tiltwise

**Portfolio research with traceable calculations and reviewed conclusions.**

Tiltwise serves independent investment teams and portfolio advisers preparing recurring equity-style reviews. It turns supplied portfolio and benchmark allocations into an evidence-linked brief covering performance, exposures, risk and declared scenarios. The owner controls research scope, source selection, release and changes to the operating system.

Repository <https://github.com/Siyezzz/DSPF> uses branch `main`. Tiltwise is the company name. The private submission copy adds the confirmed author and student ID to this README during packaging. Personal identity stays outside the public repository.

## Start with the delivered product

- Read the accepted [September report](docs/evidence/released/2026-09/reading.html) and [October report](docs/evidence/released/2026-10/reading.html) in a browser.
- Inspect their [release records](docs/evidence/released/README.md). Each complete private export reproduced 144 metrics, six accepted role returns and four clean reviews. The public selection includes derived reports and exact release records. Raw provider inputs and private execution traces are excluded.
- Follow the [submission guide](docs/submission.md) for the deliverable map and verification sequence.

## Setup and offline run

The verified environment is Windows with Python 3.14, Node.js 24.15 or newer and Git. Python calculations use the standard library. No pip installation is required. Node checks the optional extension syntax. The offline example needs no API key, model service, network access or sandbox configuration.

From the repository root in PowerShell run the following commands. Each demo uses a new directory and preserves existing inputs.

```powershell
$client = Join-Path $env:TEMP ('tiltwise-demo-' + [guid]::NewGuid())
py -3.14 -B .\plugin-src\qt\scripts\run_demo.py --project $client
py -3.14 -B .\src\style_snapshot.py .\tests\fixtures\portfolios.csv 2020-02
```

The first command produces and reproduces eleven synthetic strategy trials, saves `demo-result.json` with `verified` set to true and writes `calculation/research-report.md`. It demonstrates the independent numerical engine with zero model calls. The second command demonstrates the original portfolio-style calculator using the supplied synthetic fixture. Synthetic results do not represent observed investment performance.

## Team and operating workflow

The [annotated diagram and role contracts](docs/workflow.md#annotated-workflow) describe the analyst, writer, evidence critic, controls critic, operations role and improvement evaluator. Their inputs, outputs, tools, skills, knowledge and permissions are documented alongside dependencies and handoffs. Five [reusable skills](.github/skills) and the [agent prompts](.github/agents) are included.

Python calculates financial metrics, validates identities, freezes the candidate, enforces two clean rounds of both critics and persists recoverable state. Models interpret and challenge the evidence. The owner approves delivery of the exact reviewed candidate. The [company brief](docs/company.md) explains the customer, product and research-only mandate. The [execution record](docs/evidence/corrected-research.md) documents the separate-role workflow used for the accepted reports, updates and recovery.

Fresh model-assisted work uses a configured host with its own credentials. Follow the [manual host recipe](docs/workflow.md#manual-host-io-recipe) for the demonstrated operating route. Credentials and local configuration stay outside the project. The historical accepted outputs can be inspected offline without repeating model calls.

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

## File guide

| Component | Location |
| --- | --- |
| Company, customer and product | [Company brief](docs/company.md), [company policy](company.json) |
| Team, workflow, skills and handoffs | [Workflow guide](docs/workflow.md), [agent roles](.github/agents), [skills](.github/skills) |
| Deterministic financial calculations | [Analytics](src/analytics.py), [style calculator](src/style_snapshot.py) |
| Durable controller and presentation | [Tiltwise controller](src/tiltwise.py), [delivery verifier](src/verify_delivery.py) |
| Source acquisition and example requests | [Acquisition](src/acquire.py), [house mandate](examples/mandate.json), [synthetic fixtures](tests/fixtures) |
| Product outputs and operating evidence | [Accepted reports](docs/evidence/released/README.md), [execution record](docs/evidence/corrected-research.md) |
| Verification and submission | [Verification register](docs/verification.md), [submission guide](docs/submission.md) |
| Every tracked file and its purpose | [Complete file guide](docs/file-guide.md) |
| Additional quantitative research component | [QT source and scope](plugin-src/qt/README.md) |

## Packaging

Commit final changes before packaging. The [package command](src/tiltwise.py) creates an archive from the tracked project and includes complete selected Git ancestry in a hidden `.git` directory. It excludes local credentials, configuration, runtime state and host checkpoint refs. The private identity option creates a temporary submission commit without publishing identity or changing public history. The final private archive is named `studentID-aic.zip` using the confirmed student ID. GitHub Download ZIP and `git archive` omit Git history and do not satisfy the submission requirement.
