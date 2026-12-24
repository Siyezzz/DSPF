# Tiltwise

**Portfolio research with numbers that can be traced, challenged, and reproduced.**

Tiltwise helps independent investment teams and advisers explain equity-style performance, portfolio tilts, benchmark differences, and the effect of declared scenarios. Its customer is the analyst preparing a recurring portfolio review: the useful output is a clear research brief with inspectable calculations and explicit limits.

The ambition is a repeatable research service, combining deterministic analytics with specialist interpretation and two independent reviews. Tiltwise delivers research only. It has no mandate to place trades, rebalance accounts, or guarantee investment outcomes.

**Accepted research, 24 December 2026:** the corrected [September and October briefs](docs/evidence/released/README.md) passed substantive manager inspection and were released. Each complete private export reproduced 144 metrics, six accepted role returns and four clean reviews. [Actual execution and recovery provenance](docs/evidence/corrected-research.md) records the twelve distinct peer contexts. Original defective drafts remain held. The public selection excludes full provider source and private operating history; browser and final archive verification remain separate.

## Product and implementation status

| Capability | Delivery contract | Evidence status |
| --- | --- | --- |
| Monthly style comparison | Six size/book-to-market series; high-minus-low spreads and their monthly changes | Existing standard-library calculator; historical verification is retained |
| Broader portfolio diagnostics | Multiple return horizons, supplied portfolio exposure, an explicit benchmark, and declared scenarios | 30 integrated tests and independent real-source numeric checks reported passing; declared-unit limits remain visible |
| Reviewed research | Analyst, writer, independent evidence critic, and independent controls critic | Original September and October cases reached ready with genuine writers and four clean reviews each; owner withheld release over false metric-blocking claims; fresh correction execution pending |
| Recurring operations | Durable runs, bounded revisions, recovery, exact-artifact release, and portable delivery | Controller recovery and preliminary archive checks reported successful; analyst schema alignment evaluated and adopted; final delivery and archive verification pending |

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

Host `create_session` peers on the supported provider completed the original September and October analyst/writer/review flows. Both reached ready, but the owner withheld release: the writers incorrectly described computed horizons, risk and scenarios as blocked despite `units=percent` and `unavailable=[]`, and the critics passed those drafts. The originals remain preserved. A corrected operating version requires fresh intakes from the same original requests/source, with fresh reviews; that correction execution remains pending. Traces show saved-job reads; peer tools remain available and restrictions are instructions, not a sandbox or `tools: []`. Native launch remains blocked; the peer route does not verify native journaling or memoization. Follow the [manual host recipe](docs/workflow.md#manual-host-io-recipe).

Before analyst acceptance, the October controller resumed from paused revision 3 to working revision 4 with its original pending job and evidence digest unchanged. This verifies controller recovery separately from peer execution.

After release and export, verify an existing delivery offline from the repository root:

```powershell
python .\src\verify_delivery.py .\deliveries\YYYY-MM-DD
```

`YYYY-MM-DD` is a placeholder for the export directory. The standard-library verifier reproduces the full source/request/evidence result and checks the manifest and release, candidate, four clean reviews, receipts and jobs. Receipt identifiers still require comparison with the actual host transcript; the verifier cannot independently attest host execution or report usefulness. Reported acceptance checks include four real invalid-input rejections, independent arithmetic for both original months and frozen-run reproduction. The preliminary archive predates this correction. Release/export, browser inspection and final archive acceptance remain pending in the [verification register](docs/verification.md).

The separate `focus-range-v1` experiment supported aligning the analyst's dispatched schema with its existing 1–30-entry gate. All four genuine held-out baseline/proposed outputs passed; no reliability or performance gain was shown. The one-line analyst-only schema change was independently evaluated and adopted with byte-exact rollback verified. It does not fix the semantic writer failure; mode-specific unit limitations and explicit writer/critic reconciliation address that separate defect, with fresh delivery validation still pending.

The original calculator remains available, with its existing regression suite:

```powershell
python .\src\style_snapshot.py .\tests\fixtures\portfolios.csv 2020-02
python -m unittest discover -s tests -v
```

The included fixture and [saved evidence packet](examples/synthetic-2020-02.json) are synthetic reproducibility examples. They are not observed investment performance.

## Operating data and assumptions

Tiltwise uses the Kenneth R. French Data Library's [six size/book-to-market portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), specifically value-weighted monthly returns in percent. The acquired 2026-12-21 snapshot covers July 1926 through October 2026. The acquisition tool retains the raw archive, normalized CSV, and provenance manifest privately under `.tiltwise\sources\current\`; raw provider files are not republished.

[The house mandate](examples/mandate.json) supplies six-sleeve allocation weights and declared stress shocks. Those are approved analytical assumptions, distinct from observed market returns. Provider missing-value tokens `-99.99` and `-999` must be rejected. The [verification register](docs/verification.md) records snapshot identities, completed numeric/input checks and remaining delivery checks.

## Read the results responsibly

Each material claim must identify its evidence, observation period, units, and assumptions. For the original monthly comparison, a positive high-minus-low spread means high book-to-market outperformed low book-to-market within that size group. An improving spread can still be negative. Book-to-market groups are style proxies, not estimates of fair value; these spreads do not replicate a published factor portfolio.

Declared `percent` or `decimal` units permit compounding, wealth-based risk and scenarios under that assumption and with adequate history. Normalized bytes do not independently verify the declaration. Read `units`, `metrics` and `unavailable` together; a source-unit caveat does not block metrics already computed under declared units. Distinct `source` mode preserves unknown units and blocks compounding, wealth-based risk and scenarios. Portfolio exposure requires supplied weights and a documented mapping; unclassified weight must stay visible. Benchmark comparisons require compatible periods and units. Scenarios are conditional calculations, not forecasts. Observation dates alone do not establish when data became available.

Runtime state belongs in the private `.tiltwise\runs\` directory and is not tracked. `export RUN DEST` selects delivery artifacts for inspection, not automatic publication. Deliberately selected factual numeric research extracts and derived briefs may be published with owner approval, provenance, visible declared assumptions and exact scope; public examples identify synthetic inputs, prepared replays or actual host executions. This approval does not establish a provider redistribution licence. Raw provider archives, unrelated private source, customer information, credentials and personal notes stay private.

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
