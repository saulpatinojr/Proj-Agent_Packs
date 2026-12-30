---
description: "Map a repo, team, process, or system into a Context map or System map that answers what exists, how it connects, and what a change would hit"
agent: icm-knowledge-architect
---

# Map the context

## Inputs

The subject to map (repo, team, process, or system), the boundary of the map, and the question the map must answer — including any proposed change whose impact is being asked about. The mapping pass is read-only.

## Workflow

1. Apply `icm-foundations-and-workspace-design` to fix the subject, boundary, and question.
2. Apply `context-and-system-mapping`: choose Context map (teams, processes, data linked by consumes/produces) or System map (nouns, verbs, and an impact index for a tree later agents will edit), and inventory from evidence, not memory.
3. Apply `evidence-and-source-traceability` to label every node and link observed, inferred, or not-verified.
4. Build the shelves and the impact index, answer the change question from the index, and spot-check three nodes against the real tree (`walk-test-and-validation`).

## Expected output

- The map shelves and catalog, the impact index, and the snapshot date, with out-of-scope areas stated.
- The answer to the change question, traced through the index.
- A completion report. A map restructures nothing; restructuring is a separate, approved task.

Follow the `icm-knowledge-architect-contract` instruction: report every contract section, label evidence, and state what was not verified. No moving, renaming, removing, enrolling, syncing, publishing, or creating external artifacts without explicit named-item approval from Saul.
