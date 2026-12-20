---
description: "Check whether a repository's diagram toolkit setup is healthy and on the newest stable release, without changing anything"
agent: diagram-toolkit-subject-matter-expert
argument-hint: "[repository path, default: current repository]"
---

# Check diagram toolkit health

## Inputs

The repository to check.

## Workflow

Run the diagram-toolkit-installation state report with `--latest`, the diagram-toolkit-release-maintenance release check, doctor on both installed copies, `validate` for `docs/architecture.json` when it exists, and `write_drift_guard.py --check` when the workflow exists. Change nothing. Route any problem found to diagram-toolkit-troubleshooting or diagram-toolkit-release-maintenance as a recommended next step.

## Expected output

An ANALYSIS_ONLY report under the `diagram-toolkit-subject-matter-expert-contract` instruction: installed and newest tags, install state, every check with its evidence, problems found, and the one recommended next step.
