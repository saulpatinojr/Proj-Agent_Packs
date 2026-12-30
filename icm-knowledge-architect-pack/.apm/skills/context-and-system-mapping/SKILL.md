---
name: context-and-system-mapping
description: Maps a repo, team, process, or system into an ICM Context map or System map — what exists, what consumes and produces what, and what a proposed change would hit.
---

# Context and System Mapping

Use when the question is "what is in here, how does it connect, and what would a change hit?"

> Adaptation note: the Context map and System map forms are adapted from the MIT-licensed `icm-architect` skill by RinDig (github.com/RinDig/icm-architect), implementing ICM (Van Clief & McDermott, arXiv:2603.16021). Reporting and boundary rules are this pack's contract.

## Choose the map

- **Context map** — the subject is an organisation or a body of work: shelves of teams, processes, and data, linked by `consumes:` / `produces:`.
- **System map** — the subject is a tree later agents will edit (a repo, a vault, a codebase): shelves of nouns (things) and verbs (processes) plus an impact index, filled by a gated sequence — inventory, classify, link, verify — with a check at each gate.

## Workflow

1. Apply `icm-foundations-and-workspace-design`. Fix the subject, the boundary of the map, and the question the map must answer.
2. Inventory from evidence, not from memory: file trees, configs, docs, and Saul's or the owner's statements, each labelled observed, inferred, or not-verified (`evidence-and-source-traceability`).
3. Build the shelves: one record per node, same shape, stating what it consumes, what it produces, and who owns it.
4. Link the records and generate the impact index: for each node, what points at it and what it points at. A change question is answered from the index, not by re-reading the whole tree.
5. Validate with `walk-test-and-validation`, plus a spot check: pick three nodes at random and confirm their links against the real tree.

## Boundaries

- Mapping is read-only. A map never restructures anything; restructuring is `icm-restructure-and-migration`, with its own approval gate.
- A map is a snapshot with a date. State its date and what was out of scope; never present a stale map as current.

## Output contract

- The map shelves and catalog, the impact index, and the snapshot date.
- Nodes and links labelled by evidence status; unknowns listed, not smoothed over.
- A completion report per the pack contract.
