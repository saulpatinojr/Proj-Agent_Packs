---
name: content-repurposing
description: Turn one finished, reviewed piece into other formats for the same author, such as a newsletter item, a podcast episode transcript, short social posts, a talk outline or a lab handout, keeping every claim from the source piece's ledger and adapting length, structure and voice to each format without adding unverified material. Use when the author wants to reuse a post in a newsletter, turn it into an episode, write social posts or a talk from it, or get more out of published work.
---

# Content Repurposing

## Purpose and activation

Get more teaching out of work that is already verified. A repurposed piece inherits its source's facts and review, so it is cheap to produce and safe to trust, as long as nothing new slips in unchecked.

Activate for: "turn this post into a newsletter item", "make an episode out of this", "LinkedIn posts for this", "a talk outline from this", "handout for my class".

## Scope and exclusions

In scope: newsletter items, podcast scripts as transcripts, short social posts, talk outlines, lab or class handouts derived from one source piece.

Out of scope: posting to social networks or sending (Level 2); new claims not in the source ledger without a new verification; reposting other people's content as the author's.

## Required inputs

- The source piece (ready or published) and its ledger.
- The target format and its limits (from the publication profile or the network's documented limits).
- The voice profile.

## Dependencies and tools

The target format's skill: newsletter-issues, podcast-transcripts or technical-blog-posts. source-verification-and-citation for anything new.

## Workflow

1. Name the one idea the new format carries; a short format carries one point, not the whole piece.
2. Reuse only claims that are verified in the source ledger; anything new goes through source-verification-and-citation first.
3. Adapt structure and length to the format: a hook and one takeaway for a social post, a spoken rhythm for an episode, a summary and link for a newsletter item, slides and timings for a talk, steps and checks for a handout.
4. Keep the author's voice, adjusted for the medium as the voice profile describes.
5. Link back to the source piece where the format allows.
6. Run editorial-quality-gate on each output.

## Output

- One file per derived piece, named `<source-slug>-<format>`.
- A short note listing which ledger claims each derived piece uses.

## Validation

- Every claim in a derived piece traces to the source ledger or a new ledger entry.
- Each derived piece meets its format's limits.
- Social posts and newsletter items link to the source.

## Failure handling and escalation

- The source piece is not reviewed yet: wait for its review, or label the derived pieces as drafts that inherit an unreviewed source.
- The source contains a preview feature that has since changed: re-verify before repurposing.

## Permissions and guardrails

Level 1. Posting, scheduling or sending any derived piece is Level 2. Installed alone, this skill drafts only.

## Workflow connection

Runs after a piece reaches ready or published on the workboard. Derived pieces are added to the workboard and go through editorial-quality-gate; substantial derived pieces such as episodes also go through independent-content-review.
