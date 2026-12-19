#!/usr/bin/env bash
# Lint a draft against the publication profile and check its ledger; optionally check a completion report.
# Usage: post-content-draft.sh <draft.md> [content workspace] [completion.json]
set -euo pipefail
script_dir="$(cd "$(dirname "$0")" && pwd)"
status=0
python3 "$script_dir/../tooling/content_lint.py" lint --draft "$1" --root "${2:-.}" || status=1
if [ -n "${3:-}" ]; then
  python3 "$script_dir/../tooling/content_lint.py" completion --report "$3" || status=1
fi
exit $status
