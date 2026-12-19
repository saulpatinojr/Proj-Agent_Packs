---
description: "Diagnose and repair a failed Archify install, restore, upgrade, doctor run or architecture diff workflow"
agent: archify-subject-matter-expert
argument-hint: "[the error, failing command or workflow run]"
---

# Troubleshoot Archify

## Inputs

The failing command or workflow run, its output, and what changed recently.

## Workflow

Apply archify-troubleshooting: run the read-only diagnostics, name the failing layer, apply the fix from its table that moves the repository back to the prescribed setup, and rerun every check that failed. Hand upgrades to archify-release-maintenance and first installs to archify-installation.

## Expected output

A diagnostic report under the `archify-subject-matter-expert-contract` instruction with the failing layer, the evidence, the fix, the checks before and after, and ANALYSIS_ONLY unless a fix was applied and verified.
