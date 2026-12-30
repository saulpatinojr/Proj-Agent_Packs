# <Workspace name>

Starter root entry. Copy into the workspace root as `AGENTS.md`, then fill in and delete this note. This file routes; it never holds content.

## Identity

- Workspace: <one line — what work this folder tree carries>.
- Form and recipe: <Pipeline, Record library, Knowledge bundle, Context map, System map, or a custom recipe named in one line>.
- Source of truth: <the exact material or place this workspace answers to>.
- Owner: <the person or role that decides what ships>.
- Status: <one line — what exists now>.

## Routing

| I need to... | Go to |
| --- | --- |
| <task X> | <exact relative path> |
| <task Y> | <exact relative path> |
| <task Z> | <exact relative path> |

- Each working folder states its own contract in its `CONTEXT.md`: inputs, process, outputs, check.
- Reference material, stable across runs: <exact relative path>.
- Working outputs, new each run: <exact relative path>.
- Templates and scripts live in `_templates/` and `_tools/`; instantiate by copying, never improvise.
- Number folders `01_`, `02_`, … where order matters, so folder order is process order.
- An agent that reads a different entry name gets a one-line pointer to this file, never a second copy.

For approvals — moves, removals, publishing, sends, vault operations — see the pack contract's authority table; never treat silence or a question as approval.