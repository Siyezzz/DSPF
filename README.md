# StyleScope

**A verifiable monthly equity-style monitoring service.**

**Status: StyleScope is the selected project direction; the implemented component is currently a financial calculator.** StyleScope does not appear in Lectures 1-3. Its high-minus-low calculation overlaps an exercise in the separate pandas notebook, but that does not establish that the StyleScope product was taught in the lectures. The owner has clarified that this overlap is acceptable and wants a more ambitious research product. See the [complete 154-page lecture application audit](docs/lecture-application-audit.md) for the corrected provenance, applied methods, and remaining gaps.

StyleScope combines **investment style** with **scope**, a tool for examining something closely. Here, investment style means grouping stocks by characteristics such as company size and book-to-market. High book-to-market is used as a value-style proxy; low book-to-market is used as a growth-style proxy. These classifications are not claims about whether a stock is fairly valued.

## Company, customer, and product

The customer is an analyst at a student-managed investment fund. Before each monthly investment meeting, the analyst needs to explain what changed in value-versus-growth performance without repeatedly rebuilding spreadsheets or trusting unsupported model commentary.

The proposed product is a recurring research brief and interactive dashboard containing:

1. A table of the source portfolios and their observation months.
2. Value-minus-growth spreads within small and big companies, with changes from the previous month.
3. Evidence-linked observations that distinguish the winning style from a narrowing performance gap.
4. Data limitations, an investment-meeting question, and a review record.
5. Multi-month style trends and risk comparisons, once source return units and the applicable calculation conventions are verified.
6. Portfolio style exposure and transparent what-if comparisons using supplied weights and documented portfolio mappings; missing classifications remain visible.

The customer uses it as a meeting-preparation aid, not as a trade instruction. The owner retains source selection, metric definitions, release approval, and all investment decisions. A useful delivery can conclude that the evidence is inconclusive.

The company ambition is to help analysts understand style changes, portfolio concentration, and sensitivity to declared scenarios across recurring review dates. These wider analytical features are proposed, not implemented. The current two-month calculation is the foundation rather than the complete product scope.

## Current implementation

The implementation was written in a separate repository following lecture engineering methods. The elementary spread formula and course input overlap the pandas notebook and are attributed accordingly. The StyleScope name and customer-facing service are not lecture examples; standard financial calculations are not claimed as novel. The earlier course exercises remain unchanged in their own repositories.

| Milestone | Status |
| --- | --- |
| Company, customer, question, and quality contract | StyleScope selected; broader analytical scope proposed above |
| Deterministic monthly evidence calculation | Implemented; run and check commands below |
| GPT research and independent Critic team | Proposed; verify actual roles and handoffs before claiming implementation |
| Controller gates, persistent state, and recovery | Proposed, not implemented |
| Reviewed report delivery and evaluated improvement | Proposed, not implemented |

The current program produces JSON evidence, not an AI-written brief. It does not call a model, run an agent team, connect to a broker, or predict future returns. This foundation alone is not the completed final project.

## Financial question and calculation

For a requested month, compare the high and low book-to-market portfolios within each size group. Repeat for the immediately preceding calendar month, then calculate the spread changes.

For size group $s$ and observation month $t$:

$$
V_{s,t} = R_{s,\mathrm{HiBM},t} - R_{s,\mathrm{LoBM},t}
$$

$$
\Delta V_{s,t} = V_{s,t} - V_{s,t-1}
$$

A positive spread means the high book-to-market portfolio outperformed its low book-to-market counterpart. A positive change means the spread increased; it does **not** necessarily mean the high book-to-market portfolio outperformed that month. No size-group averaging or factor replication is claimed.

Calculations use decimal arithmetic without intermediate rounding. Values and spread differences remain in **original source units**. The course CSV does not declare units or publication timestamps, so the prototype must not label its values as percentages, infer real-time availability, or compound returns without resolving those limitations.

## Setup and run

The financial core uses only the standard library and has been tested on Python 3.14.3. No package installation, model credentials, or network access is needed for its tests. Compatibility with other Python versions has not been verified.

From this project folder in PowerShell:

```powershell
python .\src\style_snapshot.py .\tests\fixtures\portfolios.csv 2020-02
python -m unittest discover -s tests -v
```

The included fixture is **synthetic**, hand-constructed test data. It is not a financial source or an investment-performance result. Its expected small-company spread changes from `-3` to `-1`, an increase of `2`; the big-company spread changes from `1` to `-2`, a decrease of `3`.

The [saved synthetic packet](examples/synthetic-2020-02.json) was generated by the CLI and is checked against fresh calculations by the test suite. The synthetic fixture uses LF line endings, enforced by Git attributes, so checkout preserves its source digest.

The existing course input can be examined locally without copying it into this repository:

```powershell
python .\src\style_snapshot.py ..\six_Portfolios.csv 2018-09
```

This second command depends on a file outside the repository and is not a self-contained final-submission workflow. A documented, redistributable input snapshot or approved replacement must be included before packaging. An invalid input exits nonzero, writes an explanation to stderr, and emits no JSON packet.

## Evidence and quality contract

Every successful packet contains the requested and prior observation months, the six selected portfolio values for each month, raw source line numbers, the source filename and SHA-256 integrity digest, the calculated spreads and changes, and explicit limitations. Decimal values are JSON strings to preserve their representation.

The core rejects malformed dates, ambiguous headers, duplicate observations, malformed rows, missing required months, and invalid selected financial values. It selects no observation after the requested month. This observation cutoff is not proof of point-in-time availability: the input lacks publication dates and revision history.

The upcoming report is acceptable only when its numbers reproduce from the packet, its claims cite supporting evidence, periods and units agree, independent review is complete, and the owner approves the exact reviewed artifact. A fluent report is not sufficient evidence of correctness.

## Agent host and lecture alignment

The agent stage will use GPT in the current VS Code/Copilot environment rather than Kimi Code. The lecture's separation of roles, deterministic gates, durable state, fresh Critic review, recovery, and evaluated improvement remains unchanged. A host-native package may expose those capabilities; a Kimi-specific plugin is not mandated by the final-project brief.

The local and online QT specifications differ in packaging and some review details. This project uses their workflow principles for a monitoring company; it does not claim to implement the full QT trading-research specification or its commands.

See [the task brief and staged implementation contract](docs/plans/task.md) for the preserved prototype contract and proposals, and [the page-by-page audit](docs/lecture-application-audit.md) for every lecture page's actual application or reasoned disposition. An introductory page, host alternative, or optional output format need not become a product feature.

## File guide

- [Task brief](docs/plans/task.md): the customer question, allowed data, checks, and build sequence.
- [Financial core](src/style_snapshot.py): validated CSV-to-evidence calculation and CLI.
- [Focused tests](tests/test_style_snapshot.py): arithmetic, cutoff, input rejection, and CLI behavior.
- [Synthetic fixture](tests/fixtures/portfolios.csv): deliberately simple values for independent verification.
- [Saved synthetic packet](examples/synthetic-2020-02.json): actual CLI output, not an agent run or historical investment evidence.
- [Verification record](docs/verification.md): executed checks, limitations, and remaining work.
- [Engineering instructions](AGENTS.md): shareable coding and evidence rules.
- [Lecture application audit](docs/lecture-application-audit.md): all 154 pages, corrected provenance, evidence gaps, and previously considered alternatives.
- [Git workflow](docs/git-workflow.md): explicit staging, focused checks, meaningful commits, safe push, and remote verification.

## Submission and repository status

Repository: <https://github.com/Siyezzz/DSPF>. The project uses the dedicated `final-project` branch and the existing SSH authentication. Local development history and the unrelated upstream scaffold history are preserved separately; publishing this branch does not replace remote `main` or rewrite either history. Follow the [Git workflow](docs/git-workflow.md); successful publication requires a verified remote commit, not merely a configured remote.

Before final submission, identify the student by their confirmed name and student ID, finish the agent workflow, preserve meaningful development commits, and create `studentID-aic.zip` from the actual local project including the complete hidden `.git` directory. Do not use GitHub Download ZIP or `git archive`. Exclude credentials and private notes from both files and history. The current foundation is not ready to package as the final submission.

