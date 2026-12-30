---
name: technical-to-document-translation
description: Turns technical work — architecture, code, ADRs, runbooks, diagrams, research — into explanations, tutorials, how-to guides, talks, and draft content a named audience can act on, with every claim traceable to its source.
---

# Technical to Document Translation

Use when a technical result must become something written for people: an explanation, tutorial, how-to guide, runbook summary, talk, script, or HCW draft.

## Workflow

1. Apply `icm-foundations-and-workspace-design` to fix direction, audience, and source of truth. Name the technical source exactly: repo and path, ADR, diagram, runbook, or handoff packet, with its version or date.
2. Inventory what the source actually says, using `evidence-and-source-traceability`. Separate implemented, planned, proposed, illustrative, and not verified. Never upgrade a proposal into a fact while translating.
3. Choose the document shape for the reader's task: explanation (why and how it fits together), tutorial or how-to (steps to an outcome), reference (facts to look up), or narrative content (talk, script, post). Keep the shapes separate; do not mix a procedure into an explanation.
4. Translate, do not transcribe: keep technical terms that carry meaning, explain them once in the audience's terms, keep numbers, limits, and names exactly as the source states them, and keep the trade-offs and residual risks the source records. Plain language leads; detail follows.
5. Check every carried claim and quote against the source (`evidence-and-source-traceability`). Label anything unchecked not-verified.
6. Package the result with `icm-handoff-and-decision-packets`: SOURCE names the technical origin, DECISION records shape and audience choices, HANDOFF names who reviews next (typically the HCW editor for edit, the owning cloud specialist for technical accuracy).

## Boundaries

- HCW content is delivered as a draft only. Never publish, send, or post it.
- Do not correct the technical source while translating. If the source looks wrong, flag it in the handoff for the owning specialist; do not silently fix engineering by editing prose.
- Route document governance (lifecycle, style system, publishing readiness) to the Cloud Documentation Archivist pack; this Skill covers the translation itself.

## Output contract

- The document or draft, in the shape chosen, with its audience stated.
- A claim check record: claims carried, sources checked, items labelled not-verified.
- SOURCE, DECISION, and HANDOFF artefacts, and a completion report per the pack contract.
