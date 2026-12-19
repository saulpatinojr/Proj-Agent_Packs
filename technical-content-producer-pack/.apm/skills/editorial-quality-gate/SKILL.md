---
name: editorial-quality-gate
description: Run the self-edit and readiness gate on a content draft before review, covering structure and takeaway, the voice check against the author's profile, a scan for phrases and patterns that make writing read as machine-generated, the publication's banned phrases, punctuation rules and limits, readability, link and code checks, and a read-aloud pass. Use when a draft is finished and before it goes to review, when a draft sounds generic or like AI, or when a piece must meet a site's quality score or format rules.
---

# Editorial Quality Gate

## Purpose and activation

Catch what makes readers stop trusting a piece before anyone else sees it. The gate is the author's own standard made checkable.

Activate for: a finished draft; "edit this"; "it sounds like AI"; "tighten it"; "will this pass the site's checks"; before every reviewer handoff.

## Scope and exclusions

In scope: structure, takeaway, voice, machine-writing tells, banned phrases, punctuation and casing rules, length and element limits, readability, links, code checks and the final read-aloud.

Out of scope: fact verification (source-verification-and-citation) and the independent verdict (independent-content-review).

## Required inputs

- The draft.
- The voice profile and publication profile.
- `ai-tell-catalog.md` in this skill folder.

## Dependencies and tools

A local shell for word counts, pattern scans and code syntax checks; the publication's own lint or quality checker when the author has it.

## Workflow

1. Structure: the takeaway is in the first section; every heading earns its place; the ending gives the summary format the publication asks for.
2. Voice: read three paragraphs next to a sample of the same format; rewrite any sentence the author would not say aloud.
3. Machine-writing scan: search for every pattern in the catalog and the voice profile's "never" list. Rewrite each hit; do not just swap a synonym.
4. Publication rules: banned phrases, punctuation (for example no long dashes when the profile says so), casing, heading rules, minimum and maximum words, headings and modules, required sections.
5. Readability: one idea per paragraph, sentences that can be read in one breath, terms defined once, no wall of text longer than the profile allows.
6. Links: every link opens and its text says where it goes. Code: syntax check every block.
7. Read aloud, start to finish, at speaking pace. Fix anything that trips.
8. Record the gate result: each check, what was found, what changed.

## Output

- The edited draft.
- A gate record: checks, hits, fixes and anything left for the reviewer.

## Validation

- Zero hits remain from the catalog, the "never" list and the banned phrases, or each remaining hit is justified.
- All publication limits are met.
- Every code block passed a syntax check or is marked.

## Failure handling and escalation

- The draft fails structure (no clear takeaway): send it back to the drafting skill rather than polishing it.
- The publication's checker is unavailable: run the pack's own scan, report the site checker as not run.
- The author's voice and the site's rules conflict: follow the publication profile on format, the voice profile on wording, and note it.

## Permissions and guardrails

Level 1. Installed alone, it edits drafts only and runs local checks. It never uploads a draft to an external checker or model.

## Workflow connection

Runs in the producer's SELF-EDIT step after any drafting skill and before independent-content-review, and again after review corrections.
