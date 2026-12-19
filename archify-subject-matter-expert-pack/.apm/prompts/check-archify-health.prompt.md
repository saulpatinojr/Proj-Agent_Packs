---
description: "Check whether a repository's Archify setup is healthy and on the newest stable release, without changing anything"
agent: archify-subject-matter-expert
argument-hint: "[repository path, default: current repository]"
---

# Check Archify health

## Inputs

The repository to check.

## Workflow

Run the archify-installation state report with `--latest`, the archify-release-maintenance release check, doctor on both installed copies, `validate` for `docs/architecture.json` when it exists, and `write_drift_guard.py --check` when the workflow exists. Change nothing. Route any problem found to archify-troubleshooting or archify-release-maintenance as a recommended next step.

## Expected output

An ANALYSIS_ONLY report under the `archify-subject-matter-expert-contract` instruction: installed and newest tags, install state, every check with its evidence, problems found, and the one recommended next step.
