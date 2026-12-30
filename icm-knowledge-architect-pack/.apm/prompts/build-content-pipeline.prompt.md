---
description: "Design an ICM Pipeline workspace for repeatable content work, with factory material apart from per-run product and a named check at every stage"
agent: icm-knowledge-architect
---

# Build a content pipeline

## Inputs

One real run of the content work walked through start to finish (intake, research, draft, edit, packaging), the factory material that stays the same every run (voice, brand rules, schemas, templates), who owns each stage, and what the finished draft package looks like. Read the supplied files before asking.

## Workflow

1. Apply `icm-foundations-and-workspace-design`, then `content-pipeline-workspaces`: name the repeating unit (one deliverable) and lay out only the stages that exist today as numbered folders. Confirm the target path with the user before any file or folder creation.
2. Place the factory — voice, rules, templates — in shared reference and `_templates/`; each run's work is product in its own stage folders.
3. Write a `CONTEXT.md` per stage naming inputs, process, outputs, the check that passes work forward, and the stage owner (intake and strategy owner, writer, HCW editor, social packaging owner, and this Agent for structure and technical translation).
4. Apply `walk-test-and-validation`. The pipeline's last stage produces a checked draft package and stops; publishing is outside the pipeline.

## Expected output

- The pipeline tree with a contract per stage.
- The factory inventory and where each item lives.
- A completion report. All content the pipeline produces is draft-only.

Follow the `icm-knowledge-architect-contract` instruction: report every contract section, label evidence, and state what was not verified. No moving, renaming, removing, enrolling, syncing, publishing, or creating external artifacts without explicit named-item approval from Saul.
