# QT | Tiltwise strategy research

## Implementation and acceptance status

The package supports Kimi and Copilot task evidence through separate host adapters. Select `kimi-native` or `copilot-native` in the project policy. The model provider is configured by the host. Copilot use does not require installing Kimi. The same task-identity, numerical reproduction and review gates apply to both adapters.

The native package includes `/qt:start`, `/qt:evo`, two lead profiles, seven specialist profiles and a deterministic controller. Generator coverage requires three specialist returns. Each Critic round requires four returns, with fresh agent identities. Two clean full rounds on the exact frozen candidate permit finalization. Completed output is copied to `output/<run_id>/`, and `verify` rechecks the saved evidence and reproduces numerical artifacts.

The controller has been exercised with constructed host observations, including repair, review reset, timeout, pause, trace recovery, raw-input changes and failed-freeze retry. Both native journal parsers have constructed-event tests. These checks do not establish a real nested delivery through either native adapter. A prior host-start attempt failed when sandbox policy denied its configuration file watcher. Real nested execution and model-backed evolution remain acceptance gaps until separately evidenced. Evolution is experimental. Consult [its current limitations](references/evolution.md) before invoking it.

## Native operating workflow

Install this directory through the official Kimi plugin installation command, then start a fresh session and confirm that `/qt:start` and the nine profiles load. Use Python 3.14. The source directory and installed package are separate identities. Do not edit either while a run is active.

The [start skill](skills/start/SKILL.md) and [host contract](references/host-contract.md) define dispatch timing and structured results. Start with an explicit project/config/session/root identity, inspect `next`, and delegate only eligible jobs using their `native_description_marker`. Use controller `begin` with genuine spawn evidence before work proceeds, then `accept` with the matching completion evidence and result envelope. Keep leads running while their specialist receipts are accepted. All mutation commands require the latest revision. Python never substitutes for native delegation.

`pause` requires no active workers. Wall time includes pauses and downtime. `recover` reconciles the authoritative checkpoint with current observations into five buckets and repairs the trace. Inconsistent inputs, package bytes or evidence block continuation. Inspect a stale writer lock manually. The controller never steals one automatically. A terminal run remains immutable. A linked `update` requires a verified completed parent and genuinely new explicit information.

The host is trusted to supply its own real journal and correct session linkage. The parser checks journal content against the packet. The filesystem is not an independent authentication boundary, and native journal events have no session field. See [role contracts](references/roles.md) for the limitations of separate model contexts.

QT tests a declared, long-only monthly momentum rule on a balanced panel. This is a research service, not a broker, recommendation or order generator. The monthly portfolio briefs in the parent repository are separate products. The bundled two-symbol example uses **invented** adjusted prices and volumes, January 2023 to June 2024. Its sample is too small to establish performance.

## Run the offline example

Python 3.14 and its standard library are sufficient. This command needs no Copilot, Kimi, API key, network connection or OS sandbox configuration. Use a new or empty project directory. From the repository root run the following PowerShell commands.

```powershell
$client = Join-Path $env:TEMP ('qt-demo-' + [guid]::NewGuid())
py -3.14 -B .\plugin-src\qt\scripts\run_demo.py --project $client
```

The command copies the synthetic inputs, produces all numerical artifacts, independently reproduces the bundle and saves `demo-result.json`. Successful execution exits with code zero and reports `verified` as true. It refuses to overwrite an existing project. The report is `calculation/research-report.md` beneath the chosen directory. This is an offline numerical demonstration. It executes zero model calls and does not complete the native reviewed-delivery workflow.

## Environment and permissions

The submission brief requires a working prototype and reviewable verification evidence. It does not prescribe Copilot, the current OS sandbox, or a particular sandbox configuration. The QT design separately requires genuine delegation, permissions, frozen evidence and recovery. These remain relevant to its native workflow.

The development sandbox blocked the installed Kimi host's configuration watcher with an OS permission error. That observation concerns the current development environment. It does not establish that the package fails on a normal configured Kimi host. Native execution remains unverified here. Removing checks or relabeling a synthetic run cannot provide native verification. Do not disable permissions or copy credentials into this project to run the offline example.

## Reproduce the numbers without a model

Run from this directory with Python 3.14. Use an unused project path outside the plugin; the copier refuses to replace inputs. In PowerShell:

```powershell
$client = Join-Path $env:TEMP ('qt-' + [guid]::NewGuid())
py -3.14 -B .\scripts\demo.py --project $client
py -3.14 -B .\scripts\numerical.py --config "$client\qt-config.json" --output "$client\calculation"
py -3.14 -B .\scripts\check.py --pattern test_numerical.py
```

The [template](examples/synthetic-config.template.json) declares fixed policy, periods and costs. The demo pins [the input](examples/synthetic-bars.csv) by SHA-256. For a different local panel supply the same ordered schema, actual source, currency, availability, adjustment caveats and digest. Prices must be adjusted consistently; timestamps include an offset. Unsupported calendars, gaps, duplicate bars and unavailable sample boundaries are rejected. Use the original config alongside its raw panel for replay; relative data paths remain relative to that original config.

The strategy ranks trailing close returns, breaks ties by symbol and fills only at a later simulated UTC open. Cash is rounded to cents for notional, commissions and sell tax. Slippage changes the fill itself. Positions round down to lots. Warm-up cash months count in training; the next month starts OOS with carried wealth. Monthly volume is a retrospective feasibility check, not opening liquidity. The report links rounded figures to exact entries. The grid records the baseline, six sensitivity rows (including the baseline parameters), two cost and two lag stresses. All are repeated, never selected using OOS. The numerical directory alone is **not** a reviewed delivery.
