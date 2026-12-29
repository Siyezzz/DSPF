# QT strategy research: reproduce the numbers

[Read the research report](research-report.md) for a monthly momentum rule on two invented assets from January 2023 through June 2024. The six out-of-sample months illustrate why the timing assumption matters. With a one-month lag the simulated return was 29.44%; with three months it was −21.67%. The conclusion is **INCONCLUSIVE**. These data cannot establish investment merit.

The [baseline](baseline.json) contains the trade ledger, costs and performance. The [trial register](trials.json) and [robustness results](robustness.json) include all eleven trials. The [claim map](claims.json) links 29 report values to their exact evidence. The [synthetic bars](../../../plugin-src/qt/examples/synthetic-bars.csv) and [configuration template](../../../plugin-src/qt/examples/synthetic-config.template.json) are included.

## Offline check

After extracting the entire ZIP, open PowerShell in the Tiltwise directory. Use Python 3.14. If the Windows launcher does not find it, replace `py -3.14` with `&` followed by the quoted path of your Python 3.14 executable. No API key is needed.

```powershell
$client = Join-Path $env:TEMP ('qt-replay-' + [guid]::NewGuid())
py -3.14 -B .\plugin-src\qt\scripts\run_demo.py --project $client
if ($LASTEXITCODE -ne 0) { throw 'QT replay failed' }
foreach ($name in 'research-report.md','baseline.json','robustness.json','trials.json','claims.json') {
    $saved = Get-FileHash -LiteralPath (Join-Path '.\docs\evidence\qt' $name) -ErrorAction Stop
    $fresh = Get-FileHash -LiteralPath (Join-Path "$client\calculation" $name) -ErrorAction Stop
    if ($saved.Hash -ne $fresh.Hash) { throw "Mismatch: $name" }
    "Matched: $name"
}
```

Expect `verified: true`, eleven trials and five matches. The demo runs no agents, so `native_reviewed_delivery: false` is expected. The host policy label affects the configuration and overall bundle hash. Compare the five files above rather than comparing bundle hashes across policies. Numerical replay does not repeat the judgments of the reviewers.
