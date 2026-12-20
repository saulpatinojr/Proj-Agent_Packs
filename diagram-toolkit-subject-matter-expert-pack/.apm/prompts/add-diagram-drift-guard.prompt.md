---
description: "Add a baseline architecture diagram and a SHA-pinned architecture diff workflow to a GitHub repository"
agent: diagram-toolkit-subject-matter-expert
argument-hint: "[repository path, default: current repository]"
---

# Add the diagram toolkit drift guard

## Inputs

A GitHub repository where the diagram toolkit is already installed. Whether `docs/architecture.json` already exists.

## Workflow

Apply diagram-toolkit-ci-drift-guard: confirm the install with the state report, create and validate `docs/architecture.json` with the installed core skill when it is missing, write the workflow with `write_drift_guard.py` at the installed tag, check that every action is pinned to a full commit SHA, and commit. If the diagram toolkit is not installed, run diagram-toolkit-installation first.

## Expected output

A completion report under the `diagram-toolkit-subject-matter-expert-contract` instruction with the pins, whether Code Analysis is on, the validation result, the files changed, and the first workflow run's result or PREPARED_NOT_VERIFIED until a pull request has run it.
