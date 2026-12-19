# Lint a draft against the publication profile and check its ledger; optionally check a completion report.
param([Parameter(Mandatory = $true)][string]$Draft, [string]$Root = ".", [string]$Report = "")
$ErrorActionPreference = "Stop"
$tool = Join-Path $PSScriptRoot "..\tooling\content_lint.py"
python $tool lint --draft $Draft --root $Root
$status = $LASTEXITCODE
if ($Report) {
  python $tool completion --report $Report
  if ($LASTEXITCODE -ne 0) { $status = 1 }
}
exit $status
