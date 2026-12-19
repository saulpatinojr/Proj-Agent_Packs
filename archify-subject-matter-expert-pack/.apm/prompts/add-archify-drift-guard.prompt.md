---
description: "Add a baseline architecture diagram and a SHA-pinned Archify architecture diff workflow to a GitHub repository"
agent: archify-subject-matter-expert
argument-hint: "[repository path, default: current repository]"
---

# Add the Archify drift guard

## Inputs

A GitHub repository where Archify is already installed. Whether `docs/architecture.json` already exists.

## Workflow

Apply archify-ci-drift-guard: confirm the install with the state report, create and validate `docs/architecture.json` with the installed archify skill when it is missing, write the workflow with `write_drift_guard.py` at the installed tag, check that every action is pinned to a full commit SHA, and commit. If Archify is not installed, run archify-installation first.

## Expected output

A completion report under the `archify-subject-matter-expert-contract` instruction with the pins, whether Code Analysis is on, the validation result, the files changed, and the first workflow run's result or PREPARED_NOT_VERIFIED until a pull request has run it.
