---
name: content-pipeline-workspaces
description: Designs ICM Pipeline workspaces for repeatable content work — research to draft to edit to social — with factory material (voice, rules, templates) kept apart from per-run product, and a check at every stage.
---

# Content Pipeline Workspaces

Use when the same content work repeats: an HCW article, a talk, a video script, a course unit — any deliverable produced run after run.

## Workflow

1. Apply `icm-foundations-and-workspace-design`, then `icm-build-mode` with the Pipeline form. The repeating unit is one deliverable; one run is one copy of the pipeline.
2. Lay out the stages as numbered folders in the order work actually flows — for HCW typically: `01_intake` (idea, brief, sources), `02_research` (evidence and bundle, via `knowledge-bundle-from-sources`), `03_draft`, `04_edit`, `05_package` (titles, descriptions, social variants). Create only stages that exist today.
3. Put the factory where it belongs: voice and brand rules, schemas, and templates in shared reference and `_templates/`, configured once. Each run's drafts and outputs are product, in the run's own stage folders. Never edit a template in place to make one run work.
4. Name the check at every stage: who or what passes work forward. For HCW: draft does not leave `03_draft` without its source check (`evidence-and-source-traceability`); edit is the HCW editor's stage; nothing leaves the pipeline as published — the pipeline's last stage produces a draft package and stops.
5. Wire the content roles into the stage contracts: the strategist owns intake and strategy calls, the writer owns drafting, the HCW editor owns the edit check, the social role owns social packaging, and this Agent owns the pipeline's structure and the technical translation stages. One stage, one owner.
6. Validate with `walk-test-and-validation`.

## Boundaries

- Draft-only: the pipeline ends at a checked draft. Publishing, sending, and posting are Saul's steps, outside the workspace.
- Do not rebuild a pipeline that already works. Restructure requests go through `icm-restructure-and-migration` and its approval gate.

## Output contract

- The pipeline tree with a `CONTEXT.md` per stage naming inputs, process, outputs, check, and owner.
- The factory inventory (voice, rules, templates) and where each item lives.
- Walk test result and a completion report per the pack contract.
