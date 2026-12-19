---
description: "Upgrade a repository's Archify to the newest stable release with a reviewed changelog and diff, as one pull request"
agent: archify-subject-matter-expert
argument-hint: "[repository path, default: current repository]"
---

# Upgrade Archify

## Inputs

The repository to upgrade. Whether the user wants the pull request opened once the change is ready.

## Workflow

Apply archify-release-maintenance: run the release check, read every changelog entry since the installed tag, delegate the instruction diff to archify-upgrade-reviewer, upgrade both skills on a branch with the archify-installation command at the new tag, move the workflow pins with archify-ci-drift-guard's script, revalidate `docs/architecture.json`, update the `<!-- archify:start -->` section, and confirm the release check reports `current`.

## Expected output

A completion report under the `archify-subject-matter-expert-contract` instruction with both tags and commits, the changelog highlights and breaking changes, the reviewer's recommendation, every check, the files changed and the rollback.
