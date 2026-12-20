---
description: "Install the diagram toolkit into a repository the one supported way, verify it, and prepare the change for review"
agent: diagram-toolkit-subject-matter-expert
argument-hint: "[repository path, default: current repository]"
---

# Install the diagram toolkit

## Inputs

The repository to install into (the current one unless the user names another). Whether the user wants a pull request opened once the change is ready.

## Workflow

Apply diagram-toolkit-installation: inspect with the state report, stop on a conflict or a dirty tree, branch, run the prescribed pinned install for Claude Code, Codex and GitHub Copilot, verify with doctor on both copies and the lock file, write the `<!-- diagram-toolkit:start -->` section into `AGENTS.md` and `CLAUDE.md`, and commit. On a GitHub repository, continue with diagram-toolkit-ci-drift-guard when the user wants pull request diagrams. Use diagram-toolkit-troubleshooting for any failed step.

## Expected output

A completion report under the `diagram-toolkit-subject-matter-expert-contract` instruction with the tag and commit installed, the doctor results, the files changed, the branch, what is unverified and the rollback. Pushing and opening a pull request wait for the user's go-ahead unless they asked for them.
