# Prompt inventory

The pack has eight prompts, one for each primary workflow the agent routes. All of them live in `.apm/prompts/`, name `icm-knowledge-architect` as their agent, and end with the completion report defined by the always-on `icm-knowledge-architect-contract` instruction.

| Prompt | Workflow | Skills applied | Expected output | Worked example |
| --- | --- | --- | --- | --- |
| icm-this.prompt.md | Design a process, idea, or problem into an ICM workspace — or deliver a saved prompt / single Skill when a workspace is more than the work needs | icm-foundations-and-workspace-design, icm-build-mode, walk-test-and-validation, icm-handoff-and-decision-packets | Workspace (or the smaller rung), SOURCE / STRUCTURE / DECISION / HANDOFF artefacts, completion report | — |
| technical-to-document.prompt.md | Turn a technical result into a document, talk, or draft for a named audience | icm-foundations-and-workspace-design, evidence-and-source-traceability, technical-to-document-translation, icm-handoff-and-decision-packets | Document or draft in the chosen shape, claim check record, completion report | technical-to-document-workflow.md |
| document-to-technical.prompt.md | Turn a document, note, transcript, or idea into a specification or handoff packet | icm-foundations-and-workspace-design, document-to-technical-translation, evidence-and-source-traceability, icm-build-mode, icm-handoff-and-decision-packets | Specification or packet with requirements, inferred items, decisions, and open questions kept apart; gap list; completion report | document-to-technical-workflow.md |
| knowledge-bundle-from-sources.prompt.md | Build a Knowledge bundle from transcripts, interviews, or research | icm-foundations-and-workspace-design, knowledge-bundle-from-sources, evidence-and-source-traceability, walk-test-and-validation | Bundle with source records, concept notes, keep-out record, catalog index, and quote check record | — |
| restructure-workspace.prompt.md | Audit an existing folder, repo, or vault and restructure it into an ICM workspace | icm-restructure-and-migration, vault-and-second-brain-structure (vaults only), walk-test-and-validation | Inventory, classification, migration map with its approval status, parity results, completion report | — |
| build-content-pipeline.prompt.md | Design a Pipeline workspace for repeatable content work | icm-foundations-and-workspace-design, content-pipeline-workspaces, walk-test-and-validation | Pipeline tree with a contract per stage, factory inventory, completion report | — |
| map-context.prompt.md | Map a repo, team, process, or system and answer a change-impact question | icm-foundations-and-workspace-design, context-and-system-mapping, evidence-and-source-traceability, walk-test-and-validation | Map shelves and catalog, impact index, dated snapshot, traced answer, completion report | — |
| walk-test.prompt.md | Validate a workspace with the walk test | walk-test-and-validation | Pass/fail record per item with the path behind each failure, completion report | — |

## Skill to prompt

Every Skill is applied by at least one prompt.

| Skill | Primary prompt |
| --- | --- |
| icm-foundations-and-workspace-design | icm-this.prompt.md |
| icm-build-mode | icm-this.prompt.md |
| icm-restructure-and-migration | restructure-workspace.prompt.md |
| technical-to-document-translation | technical-to-document.prompt.md |
| document-to-technical-translation | document-to-technical.prompt.md |
| knowledge-bundle-from-sources | knowledge-bundle-from-sources.prompt.md |
| context-and-system-mapping | map-context.prompt.md |
| walk-test-and-validation | walk-test.prompt.md |
| icm-handoff-and-decision-packets | technical-to-document.prompt.md |
| content-pipeline-workspaces | build-content-pipeline.prompt.md |
| vault-and-second-brain-structure | restructure-workspace.prompt.md |
| evidence-and-source-traceability | technical-to-document.prompt.md |

## Prompt install behaviour

Prompts reference only installed content: they name Skills and the `icm-knowledge-architect-contract` instruction, and never refer to pack-only folders (docs, examples) by path, because those are not installed. Generated prompt layouts for the five first-class clients (Codex, Claude Code, Gemini, Kiro, GitHub Copilot) were not inspected for this draft; install behaviour is designed, not verified.
