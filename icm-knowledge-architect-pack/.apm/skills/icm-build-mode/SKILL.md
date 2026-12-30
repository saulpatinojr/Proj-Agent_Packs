---
name: icm-build-mode
description: Scaffolds the smallest ICM workspace that carries a described process, idea, or problem — Build mode, from dialogue to a walk-tested structure.
---

# ICM Build Mode

Use when a process, idea, or problem needs a new workspace. Build the smallest structure that carries the work.

> Adaptation note: Build mode is adapted from the MIT-licensed `icm-architect` skill by RinDig (github.com/RinDig/icm-architect), implementing ICM (Van Clief & McDermott, arXiv:2603.16021). Pack-specific contract and reporting are original to this pack.

## Gates that bind in build mode

Build mode does not suspend the pack contract. Two gates bind here exactly as they bind in restructure mode:

**Existing files are never relocated in build mode.** If the target workspace already holds files when the build starts, relocating any of them — moving, renaming, or "parking" them under a folder such as `_source/` or `_archive/` — is a MOVE under the contract's authority table ("Move or rename existing material"), not scaffolding. A move is forbidden until (a) the creators of the existing files are identified and (b) a migration map naming the move has been approved by Saul. Copying a file verbatim to a second location as a backup, with the original left exactly in place, is not a move and is allowed. Files you create during this build are yours to arrange. Until the gate is satisfied for a pre-existing file: build the new structure around it where it sits, refer to it by its current path, and record any relocation you judge necessary as a proposed migration map awaiting creator identification and Saul's approval — never execute it.

**Creating the workspace `AGENTS.md` is a named approval item, never an attempted write.** The root `AGENTS.md` — and any other protected agent-instruction file, including a pointer file that is an agent-instruction file — is written only with Saul's approval for that workspace. In build mode do not attempt the write: in an unattended session the approval prompt stalls the run. Prepare the content, record "Create workspace AGENTS.md" as a named approval item in the completion report with what it unblocks, mark any walk-test leg that needs the entry file as pending that approval, and continue with everything else. `CONTEXT.md` contracts are ordinary workspace files and are written normally.

## Workflow

1. Apply `icm-foundations-and-workspace-design` first. Extract the structure from how the owner describes the work — surface theirs, do not impose one. Their pauses become stage boundaries; their "I always check X before Y" becomes a check; their "it always has to follow Z" becomes factory reference material.
2. Pick the form: **Pipeline** (a sequence; the same steps run again, a deliverable each run), **Record library** (a shelf of records that accumulate), **Knowledge bundle** (shelves of linked notes; the product is the knowledge), **Context map** (shelves of teams, processes, and data linked by consumes/produces), or **System map** (shelves of nouns and verbs plus an impact index, for a tree later agents will edit). When no form fits, build from the three primitives and name the recipe in the entry file.
3. Scaffold the smallest structure: copy the pack's shipped `starters/CONTEXT.md` for each working folder contract into the target workspace — never into an agent profile home. The root entry `AGENTS.md` is NOT copied here; it is the named approval item in the gate above. Do not create folders for stages that do not exist yet, empty "misc" buckets, or speculative depth. If the whole job fits in one saved prompt, say so and do not build a workspace at all.
4. Write the contracts: root `CONTEXT.md`, and one `CONTEXT.md` per working folder. Prepare the root `AGENTS.md` content (identity plus routing table, under about 60 lines) but do not write the file — it is carried as the named approval item. A one-line pointer file for each agent that reads another entry name is written only when it is not an agent-instruction file; if it is one, it joins the approval item. Inputs are exact paths, split into working (this run) and reference (every run).
5. Apply `walk-test-and-validation`. Fix the structure — by splitting folders or editing contracts, not by moving pre-existing files (see the move gate above) and not by explaining more — until the walk works, or the remaining failures are listed as unresolved risks.

## Output contract

- The workspace tree as built, with each folder's job stated in its own contract.
- The form and recipe chosen, and any invariant breaks with reasons.
- Walk test result (see `walk-test-and-validation`); failures listed as unresolved risks, never hidden.
- Named approval items outstanding (for example: create the workspace AGENTS.md), each with what it unblocks.
- A completion report per the pack contract.
