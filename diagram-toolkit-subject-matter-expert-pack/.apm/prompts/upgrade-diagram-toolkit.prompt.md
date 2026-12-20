---
description: "Upgrade a repository's diagram toolkit to the newest stable release with a reviewed changelog and diff, as one pull request"
agent: diagram-toolkit-subject-matter-expert
argument-hint: "[repository path, default: current repository]"
---

# Upgrade the diagram toolkit

## Inputs

The repository to upgrade. Whether the user wants the pull request opened once the change is ready.

## Workflow

Apply diagram-toolkit-release-maintenance: run the release check, read every changelog entry since the installed tag, delegate the instruction diff to diagram-toolkit-upgrade-reviewer, upgrade both skills on a branch with the diagram-toolkit-installation command at the new tag, move the workflow pins with diagram-toolkit-ci-drift-guard's script, revalidate `docs/architecture.json`, update the `<!-- diagram-toolkit:start -->` section, and confirm the release check reports `current`.

## Expected output

A completion report under the `diagram-toolkit-subject-matter-expert-contract` instruction with both tags and commits, the changelog highlights and breaking changes, the reviewer's recommendation, every check, the files changed and the rollback.
