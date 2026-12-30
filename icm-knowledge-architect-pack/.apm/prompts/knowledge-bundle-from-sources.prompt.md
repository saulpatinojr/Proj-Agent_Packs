---
description: "Build a Knowledge bundle from transcripts, interviews, or research, with every quote checked against its source"
agent: icm-knowledge-architect
---

# Knowledge bundle from sources

## Inputs

The sources in scope (transcripts, interviews, research — each with origin, date, and speaker or author where known), the bundle's subject, any keep-out material Saul has named, and the artefact the bundle will feed, if decided. State which sources could not be retrieved.

## Workflow

1. Apply `icm-foundations-and-workspace-design` to fix the subject, the sources in scope, and the artefact the bundle feeds.
2. Apply `knowledge-bundle-from-sources`: write a source record per source, extract one concept per note onto same-shaped shelves, and keep the speaker's words, the synthesis, and open questions in separate labelled parts.
3. Apply `evidence-and-source-traceability` to check every quote for exact wording and correct speaker; correct, drop, or label not-verified any quote that fails.
4. Apply `walk-test-and-validation` to the finished bundle and close it with its catalog index.

## Expected output

- The bundle: source records, concept notes, keep-out record, and catalog index.
- The quote check record: quotes checked, corrected, and dropped.
- A completion report. HCW material drawn from the bundle stays in draft.

Follow the `icm-knowledge-architect-contract` instruction: report every contract section, label evidence, and state what was not verified. No moving, renaming, removing, enrolling, syncing, publishing, or creating external artifacts without explicit named-item approval from Saul.
