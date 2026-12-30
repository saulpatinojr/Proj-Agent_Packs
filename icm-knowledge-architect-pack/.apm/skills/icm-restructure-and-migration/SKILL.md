---
name: icm-restructure-and-migration
description: Audits an existing folder, repo, or vault, classifies every file, proposes a migration map for approval, then migrates and validates — Restructure mode. Never moves anything before approval.
---

# ICM Restructure and Migration

Use when an existing folder, repository, or vault needs ICM structure. Inventory before touching; propose before moving.

> Adaptation note: Restructure mode is adapted from the MIT-licensed `icm-architect` skill by RinDig (github.com/RinDig/icm-architect), implementing ICM (Van Clief & McDermott, arXiv:2603.16021). Approval, vault, and reporting rules are this pack's contract.

## Workflow

1. **Inventory before touching.** List the tree. For each area note what it is, when it was last touched, and what refers to it. Never delete or move in this pass.
2. **Find the hidden form.** Ask the owner (or infer and confirm): what is the repeating unit here? Where does work enter and leave? The mess usually contains a real pipeline, library, or map that grew without a skeleton — extract it, do not replace it.
3. **Classify every file** into one of five roles: **Catalog** (identity and routing), **Contract** (how a step works), **Factory** (stable reference), **Product** (run-specific artefacts), **Dead** (stale, duplicated, or superseded).
4. **Find what points at each file before proposing a move.** Check links inside the workspace, sibling paths, symlinks, and consumers outside it — other repos, configs, scheduled jobs, agent configs that hardcode a path. Nothing in the tree names the outside consumers, so ask the owner. Apparent disuse is not proof.
5. **Propose before moving.** Present the target tree and a migration map (old path, new path, role, referrers found). Get approval against step 4's findings. This approval is a check in a method built on checks: honour it.
6. **Migrate: copy, verify, then dispose by approval.** Confirm the workspace is tracked or backed up first. Before any copy or rename, check whether the destination already exists case-folded (on Windows and macOS, renaming to `CONTEXT.md` silently overwrites an existing `context.md`). Copy to the new home and verify parity (file count and content hash). Removing an original is a separate explicit approval naming the source path (contract authority table); without that approval, the original may move to `_archive/` only as a named entry in the approved migration map — never as an unconditional move — leaving a link where anything referred to it. Dead material goes to `_archive/` only when nothing depends on it — never delete it.
7. Apply `walk-test-and-validation`.

For Obsidian vaults and Second Brain material, also apply `vault-and-second-brain-structure`: no renames or migration of existing files until the creators of those files are identified and the migration map names them.

## Output contract

- Inventory, classification, and referrer findings.
- The approved migration map, and the approval it was given.
- Parity verification result per moved file.
- Walk test result and a completion report per the pack contract.
