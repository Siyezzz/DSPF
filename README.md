# Tiltwise

**Portfolio research with numbers that can be traced, challenged, and reproduced.**

Tiltwise helps independent investment teams and advisers explain equity-style performance, portfolio tilts, benchmark differences, and the effect of declared scenarios. Its customer is the analyst preparing a recurring portfolio review: the useful output is a clear research brief with inspectable calculations and explicit limits.

The ambition is a repeatable research service, combining deterministic analytics with specialist interpretation and two independent reviews. Tiltwise delivers research only. It has no mandate to place trades, rebalance accounts, or guarantee investment outcomes.

## Product and implementation status

| Capability | Delivery contract | Evidence status |
| --- | --- | --- |
| Monthly style comparison | Six size/book-to-market series; high-minus-low spreads and their monthly changes | Existing standard-library calculator; historical verification is retained |
| Broader portfolio diagnostics | Multiple return horizons, supplied portfolio exposure, an explicit benchmark, and declared scenarios | Implementation included; 29 integrated tests reported passing; final acceptance evidence pending |
| Reviewed research | Analyst, writer, independent evidence critic, and independent controls critic | Two genuine peer analysts executed; September rejected by schema gate, October accepted; writer, reviews and release pending |
| Recurring operations | Durable runs, bounded revisions, recovery, exact-artifact release, and portable delivery | Controller resume and preliminary archive checks reported successful; actual service delivery and final archive verification pending |

These statuses distinguish the established foundation from the current build. Source files, saved examples, and a passing calculator alone do not establish an operating agent service. The [verification register](docs/verification.md) records what has actually been checked.

## Start here

The financial core and controller use Python's standard library. Historical foundation checks used Python 3.14.3 on Windows; other versions and systems are unverified. The Tiltwise interface is:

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

Host `create_session` peers on the supported provider executed both analysts from exact saved jobs. September's 31 focus IDs failed the unchanged 1–30-entry gate; October's 27 were accepted, identical reacceptance was idempotent, and its writer job was persisted. No writer, reviews or releases are complete. Traces show the peers reading saved full jobs; tools remain available and limits are instructions. This route provides neither enforced read-only access nor `tools: []`, native journaling or native memoization. Only the native adapter declares `tools: []`; its launch remains blocked. Earlier `explore` attempts failed at zero turns. Follow the [manual host recipe](docs/workflow.md#manual-host-io-recipe).

Before analyst acceptance, the October controller resumed from paused revision 3 to working revision 4 with its original pending job and evidence digest unchanged. This verifies controller recovery separately from peer execution.

After release and export, verify an existing delivery offline from the repository root:

```powershell
python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD
```

`YYYY-MM-DD` is a placeholder for the export directory. The standard-library verifier reproduces the full source/request/evidence result and checks the manifest and release, candidate, four clean reviews, receipts and jobs. Receipt identifiers still require comparison with the actual host transcript; the verifier cannot independently attest host execution. Exact October evidence reproduction, 29 integrated tests and preliminary company archive checks are reported successful. The filename-only privacy scan does not establish arbitrary secret absence. Rendered delivery, final archive acceptance and evaluated improvement remain pending in the [verification register](docs/verification.md).

The original calculator remains available, with its existing regression suite:

```powershell
python .\src\style_snapshot.py .\tests\fixtures\portfolios.csv 2020-02
python -m unittest discover -s tests -v
```

The included fixture and [saved evidence packet](examples/synthetic-2020-02.json) are synthetic reproducibility examples. They are not observed investment performance.

## Operating data and assumptions

Tiltwise uses the Kenneth R. French Data Library's [six size/book-to-market portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), specifically value-weighted monthly returns in percent. The acquired 2026-12-21 snapshot covers July 1926 through October 2026. The acquisition tool retains the raw archive, normalized CSV, and provenance manifest privately under `.tiltwise\sources\current\`; raw provider files are not republished.

[The house mandate](examples/mandate.json) supplies six-sleeve allocation weights and declared stress shocks. Those are approved analytical assumptions, distinct from observed market returns. Provider missing-value tokens `-99.99` and `-999` must be rejected. The [verification register](docs/verification.md) records snapshot identities and keeps analytics and operating checks pending until executed.

## Read the results responsibly

Each material claim must identify its evidence, observation period, units, and assumptions. For the original monthly comparison, a positive high-minus-low spread means high book-to-market outperformed low book-to-market within that size group. An improving spread can still be negative. Book-to-market groups are style proxies, not estimates of fair value; these spreads do not replicate a published factor portfolio.

Unknown units remain in source units and prevent return compounding. Multi-horizon returns require verified return conventions and sufficient observations. Portfolio exposure requires supplied weights and a documented mapping; unclassified weight must stay visible. Benchmark comparisons require compatible periods and units. Scenarios are conditional calculations, not forecasts. Observation dates alone do not establish when data became available.

Runtime state belongs in the private `.tiltwise\runs\` directory and is not tracked. `export RUN DEST` explicitly selects delivery artifacts for review; public examples contain only synthetic or authorized redistributable information and must identify whether they are prepared replays or actual host executions. Customer information, raw private files, credentials, and personal notes stay private.

## Repository guide

- [Company and customer](docs/company.md): usefulness, analytical ambition, delivery and mandate.
- [Workflow and role contracts](docs/workflow.md): annotated architecture, tools, skills, evidence and permissions.
- [Build contract](docs/plans/task.md): implementation boundaries and acceptance milestones.
- [Verification register](docs/verification.md): current checks and unverified claims.
- [Engineering applicability and evidence](docs/lecture-application-audit.md): design decisions and required proof.
- [Legacy foundation record](docs/legacy-foundation-2026-12-21.md): dated predecessor evidence, retained without claiming fresh execution.
- [Git conventions](docs/git-workflow.md): focused review and publication on the existing `final-project` branch.
- [Original calculation](src/style_snapshot.py), [tests](tests/test_style_snapshot.py), and [synthetic input](tests/fixtures/portfolios.csv).

Repository: <https://github.com/Siyezzz/DSPF>, branch `final-project`. Existing history is preserved. Packaging, publication, and a successful remote push are separate checks.
