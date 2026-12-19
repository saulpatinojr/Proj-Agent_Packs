# Report which Technical Content Producer working files a content workspace has; reads names and counts only.
param([string]$Root = ".")
$ErrorActionPreference = "Stop"
python (Join-Path $PSScriptRoot "..\tooling\content_lint.py") preflight --root $Root
exit $LASTEXITCODE
