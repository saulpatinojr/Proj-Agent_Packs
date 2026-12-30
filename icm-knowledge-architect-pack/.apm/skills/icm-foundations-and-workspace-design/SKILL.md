---
name: icm-foundations-and-workspace-design
description: Establishes ICM scope, direction, audience, source of truth, and the ten ICM invariants before any workspace is built, restructured, or translated across the technical/content bridge.
---

# ICM Foundations and Workspace Design

Start here for every task in this pack. Establish the work before structuring it.

> Adaptation note: the ICM invariants and primitives in this Skill are adapted from the MIT-licensed `icm-architect` skill by RinDig (github.com/RinDig/icm-architect), which implements Interpretable Context Methodology (Van Clief & McDermott, arXiv:2603.16021). The bridge, contract, and workflow material around them is original to this pack.

## Discovery

Capture: direction (technical to document, document to technical, or structure only), audience and their task, source of truth and its version, the repeating unit of work, what stays the same every run (factory) versus what is new each run (product), where work enters and leaves, who checks what before work continues, and what "done" looks like. Mark unknowns rather than filling them with defaults.

## The ten ICM invariants

1. **One folder, one job.** Each folder does a single step or holds a single kind of thing, and states its own purpose in a file inside itself. The structure is the documentation.
2. **A small, stable entry file.** `AGENTS.md` at the root answers "where am I, where does everything live, where do I go for task X" and nothing else. It routes; it never holds content. A tool that looks for another name gets a one-line pointer to it, never a second copy.
3. **Numbering encodes order.** `01_`, `02_`, … where sequence matters, so the folder order is the process order.
4. **Every working folder has a contract.** A `CONTEXT.md`: what it reads (inputs), what it does (process), what it writes (outputs), and how it is checked.
5. **Factory apart from product.** Reference material that is stable across runs (rules, voice, schemas, templates) lives apart from working artefacts that are new every run (outputs, drafts). References constrain; inputs are worked on.
6. **Every step ends at a check.** Each output is a plain file a person can open, edit, and save. Nothing moves on until it passes the check its stage names: a person, a script, or a small model. A failed check stops the run there — a wrong turn caught early is not amplified downstream.
7. **Load only what the step needs.** A step reads its contract, its references, and its inputs — never the whole workspace. Prevent overload; do not compress after the fact.
8. **Plain text, linkable, queryable.** Markdown plus YAML frontmatter. One home per fact; a link beats a copy. Links and input paths are relative and must resolve.
9. **Status lives on disk.** What exists, or one status line in the file it describes. Generated indexes are rebuilt by script, never hand-edited.
10. **Instantiate by copying.** A new unit of work is a copy of a template, not a blank page. Templates live in `_templates/`, scripts in `_tools/`.

Invariants are defaults: when a situation genuinely needs a break, break one on purpose and write why in the nearest `CONTEXT.md` or `AGENTS.md`.

## Three primitives

- **Sequence** — numbered folders; each step's output is the next step's input.
- **Shelf** — a folder of same-shaped files, each copied from one template.
- **Catalog** — a small file that points down and stores no content: `AGENTS.md`, a `CONTEXT.md`, a generated index.

Every workspace form (Pipeline, Record library, Knowledge bundle, Context map, System map) is a recipe over these three. Nest them freely; each level keeps its own small catalog.

## Output contract

- A scope record: direction, audience, source of truth, repeating unit, factory/product split, unknowns.
- The form chosen (or "no workspace — a saved prompt or single Skill is enough"), with the reason.
- The invariant breaks, if any, each with its reason recorded.

Do not call a design settled until the source of truth, the check at each step, and the next safe action are visible.
