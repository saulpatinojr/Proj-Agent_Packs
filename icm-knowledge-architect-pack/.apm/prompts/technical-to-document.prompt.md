---
description: "Turn a technical result into a document, talk, or draft for a named audience, with every claim checked against its technical source"
agent: icm-knowledge-architect
---

# Technical to document

## Inputs

The technical source (repo and path, ADR, diagram, runbook, research, or handoff packet, with its version or date), the named audience and their task, and the document shape wanted — explanation, tutorial, how-to, reference, talk, script, or HCW draft. State which of these are missing.

## Workflow

1. Apply `icm-foundations-and-workspace-design` to fix direction (technical to document), audience, and source of truth.
2. Apply `evidence-and-source-traceability`: inventory what the source actually says, separating implemented, planned, proposed, illustrative, and not verified.
3. Apply `technical-to-document-translation`: choose the shape for the reader's task, translate without transcribing, keep numbers, limits, names, and trade-offs exactly as the source states them, and check every carried claim and quote.
4. Apply `icm-handoff-and-decision-packets` to package SOURCE, DECISION, and HANDOFF — naming the reviewer for technical accuracy and the editor for the draft.

## Expected output

- The document or draft in the chosen shape, with its audience stated. HCW content is a draft only; nothing is published, sent, or posted.
- The claim check record, with unchecked items labelled not-verified.
- A completion report.

Follow the `icm-knowledge-architect-contract` instruction: report every contract section, label evidence, and state what was not verified. No moving, renaming, removing, enrolling, syncing, publishing, or creating external artifacts without explicit named-item approval from Saul.
