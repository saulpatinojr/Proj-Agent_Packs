# ICM Knowledge Architect Pack

This pack is the bridge Agent between technical work and documentation and content, using ICM (Interpretable Context Methodology) workspaces: folder structure as agent architecture. It translates in both directions — technical work into documents and content, and documents, notes, and transcripts into structured technical specifications and handoffs.

## What is in the pack

- `apm.yml` and `.apm/`: the canonical source. It holds one agent (`icm-knowledge-architect`), 12 Skills, the always-on `icm-knowledge-architect-contract` instruction and 8 workflow prompts. Every vendor file is generated from here at install time.
- `starters/`: the AGENTS.md and CONTEXT.md starters build mode copies into a target workspace, never into an agent profile home.
- `docs/`: design decisions, source traceability and the prompt inventory.
- `compatibility/`: capability map, compatibility matrix, vendor sources and `tool-permissions.yml`.
- `hooks/`: no native hooks ship in this pack; see the README there.
- `templates/`: the handoff packet, migration map, walk-test record and completion report templates the workflows produce.
- `examples/`: worked walkthroughs of the two translation directions.
- `tests/`: Skill coverage, capability coverage, trigger cases and the report contract.

## Prompts

| Prompt | Use it to |
| --- | --- |
| `icm-this` | Design a process, idea, or problem into an ICM workspace, or hear plainly that a workspace is more than the work needs |
| `build-content-pipeline` | Design a Pipeline workspace for repeatable content work, factory apart from product, with a named check at every stage |
| `restructure-workspace` | Audit an existing folder, repo, or vault and restructure it: migration map first, approval before anything moves |
| `technical-to-document` | Turn a technical result into a document, talk, or draft for a named audience, with every claim checked against its source |
| `document-to-technical` | Turn a document, note, transcript, or idea into a structured technical specification or handoff packet |
| `knowledge-bundle-from-sources` | Build a Knowledge bundle from transcripts, interviews, or research, with every quote checked against its source |
| `map-context` | Map a repo, team, process, or system into a Context map or System map |
| `walk-test` | Run the ICM walk test on a workspace and report pass or fail per item, with the file behind each failure |

## Boundaries

The Agent structures, translates, and hands off. It does not design cloud architecture, write implementation code, or make security calls: that work is packaged as a HANDOFF for the owning specialist. HCW content stays in draft until Saul chooses, and no existing file is moved, renamed, or migrated without creator identification and an approved migration map. Document governance itself belongs to the Cloud Documentation Archivist pack; this pack designs the workspace the work lives in and carries material across the boundary.
