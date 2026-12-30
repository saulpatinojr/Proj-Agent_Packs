---
description: "Design a process, idea, or problem into an ICM workspace, or state plainly that a workspace is more than the work needs"
agent: icm-knowledge-architect
---

# ICM this

## Inputs

The user's description of the process, idea, or problem, plus whatever is supplied of: one real run walked through start to finish, what stays the same every run versus what is new, where they stop and check something, what "done" looks like, and who else touches the work. Read the supplied files before asking. Mark anything still unknown as unknown; do not fill it with defaults.

## Workflow

1. Apply `icm-foundations-and-workspace-design`: record direction, audience, source of truth, the repeating unit, and the factory/product split.
2. Decide the rung honestly: if the job fits in one saved prompt or a single Skill, deliver that and stop — do not build a workspace.
3. Apply `icm-build-mode`: pick the form (Pipeline, Record library, Knowledge bundle, Context map, or System map), confirm the target path with the user before any file creation, then scaffold the smallest structure that carries the work and write the root `AGENTS.md`, the root `CONTEXT.md`, and one `CONTEXT.md` per working folder, each naming its check.
4. Apply `walk-test-and-validation` and fix the structure until the walk works, or list the failures as unresolved risks.

## Expected output

- The workspace (or the saved prompt / single Skill, when that is the right rung), with the form and recipe named in the entry file.
- The SOURCE, STRUCTURE, DECISION, and HANDOFF artefacts from `icm-handoff-and-decision-packets`.
- A completion report.

Follow the `icm-knowledge-architect-contract` instruction: report every contract section, label evidence, and state what was not verified. No moving, renaming, removing, enrolling, syncing, publishing, or creating external artifacts without explicit named-item approval from Saul.
