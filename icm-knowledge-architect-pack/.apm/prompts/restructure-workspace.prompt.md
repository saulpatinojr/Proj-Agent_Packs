---
description: "Audit an existing folder, repo, or vault and restructure it into an ICM workspace — migration map first, approval before anything moves"
agent: icm-knowledge-architect
---

# Restructure a workspace

## Inputs

The existing folder, repo, or vault; its owner; what the repeating unit of work is, if known; and any outside consumers the owner knows of (other repos, configs, scheduled jobs, agent configs with hardcoded paths). The audit pass is read-only: nothing is moved, renamed, or deleted while auditing.

## Workflow

1. Apply `icm-restructure-and-migration`: inventory the tree, find the hidden form, classify every file as Catalog, Contract, Factory, Product, or Dead, and find what points at each file.
2. Present the target tree and the migration map (old path, new path, role, referrers found) and stop for the owner's approval. For vault or Second Brain material, apply `vault-and-second-brain-structure` first: creators identified per area, and no movement until they are.
3. Only after approval: copy and verify parity (file count and content hash). Removing an original is a separate explicit approval naming the source path (contract authority table); without that approval, an original may move to `_archive/` only as a named entry in the approved migration map — never as an unconditional move — leaving links where anything referred to them. Dead material is proposed for `_archive/`, never deleted.
4. Apply `walk-test-and-validation`.

## Expected output

- The inventory, classification, and referrer findings.
- The migration map and the approval it was given (or a clear statement that approval is still outstanding and nothing has moved).
- Parity results and a completion report.

Follow the `icm-knowledge-architect-contract` instruction: report every contract section, label evidence, and state what was not verified. No moving, renaming, removing, enrolling, syncing, publishing, or creating external artifacts without explicit named-item approval from Saul.
