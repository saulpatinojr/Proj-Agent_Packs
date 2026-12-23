---
name: newsletter-issues
description: Assemble newsletter issues for a technical audience with a lead story, curated links each summarised in the author's own words, the author's new pieces, a teaching tip and a clear close, with a subject line and preview text, plain-text-safe formatting and verified links. Use when the author wants a newsletter issue, a weekly or monthly roundup, a digest of their recent posts, or an email to subscribers drafted.
---

# Newsletter Issues

## Purpose and activation

Give subscribers one issue worth opening: something they did not know, in the author's voice, with every link checked. The issue points to the author's work and to the best primary sources of the period.

Activate for: "draft this week's newsletter", "monthly roundup", "digest of my posts", "email my subscribers", a workboard row with format newsletter.

## Scope and exclusions

In scope: issue structure, curation, summaries, subject line and preview text, links, and plain-text and HTML-safe formatting.

Out of scope: sending, scheduling or importing the subscriber list (Level 2); collecting subscriber data; copying other newsletters' text.

## Required inputs

- The period the issue covers.
- The author's pieces published or ready in that period, from the workboard.
- Candidate links: announcements, release notes, docs updates, community work the author rates.
- The newsletter's section structure from the publication profile, or agreement to a default.

## Dependencies and tools

source-verification-and-citation for every link and fact; web access to open each linked page; voice-and-author-profile.

## Workflow

1. Pick one lead story: the most useful thing for the reader this period, ideally the author's own piece or a significant release explained.
2. Curate three to seven links. Open each one; drop anything you cannot open or that does not say what its title implies.
3. Summarise each link in one or two sentences in the author's words: what it is, why the reader should care. No copied blurbs.
4. Add one teaching tip or "Did you know" that is sourced.
5. Close with the call to action from the publication profile (reply, try the lab, join the session) and nothing pushier.
6. Write the subject line (under about 60 characters) and preview text that match the lead, without clickbait, as the draft's front matter `title` and `preview`, so the draft lint and the reviewer read them like any other piece.
7. Format so it reads in plain text: short paragraphs, links on their own words, no layout that breaks without HTML.
8. Hand to editorial-quality-gate.

## Output

- The issue draft with front matter (`title` for the subject line, `preview`, `date`), sections and links.
- Ledger entries for each link and fact.

## Validation

- Every link was opened and matches its summary.
- Summaries are the author's own words.
- Subject line matches the lead story.
- Reads correctly as plain text.

## Failure handling and escalation

- A quiet period: run a shorter issue built around one teaching tip and one of the author's older pieces that is still current.
- A link is paywalled or behind sign-in: say so in the summary or drop it.
- The issue would include an unannounced employer or client detail: cut it.

## Permissions and guardrails

Level 1 for drafts. Sending, scheduling or uploading to an email service is Level 2. Never handle subscriber addresses. Installed alone, this skill only drafts.

## Workflow connection

Pulls ready and published pieces from content-strategy-and-workboard, can start from content-repurposing, and goes through editorial-quality-gate and independent-content-review before handoff.
