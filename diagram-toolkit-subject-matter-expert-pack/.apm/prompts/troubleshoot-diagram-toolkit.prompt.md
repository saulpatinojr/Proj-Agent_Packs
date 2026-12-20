---
description: "Diagnose and repair a failed diagram toolkit install, restore, upgrade, doctor run or architecture diff workflow"
agent: diagram-toolkit-subject-matter-expert
argument-hint: "[the error, failing command or workflow run]"
---

# Troubleshoot the diagram toolkit

## Inputs

The failing command or workflow run, its output, and what changed recently.

## Workflow

Apply diagram-toolkit-troubleshooting: run the read-only diagnostics, name the failing layer, apply the fix from its table that moves the repository back to the prescribed setup, and rerun every check that failed. Hand upgrades to diagram-toolkit-release-maintenance and first installs to diagram-toolkit-installation.

## Expected output

A diagnostic report under the `diagram-toolkit-subject-matter-expert-contract` instruction with the failing layer, the evidence, the fix, the checks before and after, and ANALYSIS_ONLY unless a fix was applied and verified.
