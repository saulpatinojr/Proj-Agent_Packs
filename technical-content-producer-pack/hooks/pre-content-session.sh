#!/usr/bin/env bash
# Report which Technical Content Producer working files a content workspace has; reads names and counts only.
set -euo pipefail
script_dir="$(cd "$(dirname "$0")" && pwd)"
python3 "$script_dir/../tooling/content_lint.py" preflight --root "${1:-.}"
