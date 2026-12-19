# Blog post, from workboard to handoff

Synthetic example on Example Cloud Notes.

## Request

"Write the next post: per-agent budgets on our AI platform, for architects."

## What the producer did

1. Orient: read the voice profile, publication profile (minimum 650 words, three headings, module grammar, no long dashes, closing section "TL;DR") and workboard.
2. Plan: the topic was not yet published; takeaway "you can cap an agent's spend and your code can tell a budget stop from a rate limit". Layout: whiteboard lesson, since the last two posts were build logs.
3. Source: a ledger of 16 claims, each checked on the platform's official documentation and dated, including that the feature is in preview (source-verification-and-citation).
4. Draft: hook from a workshop question, a diagram of the four spending fences, a REST body and a client snippet that tells the budget error apart, a fact box on the reporting delay (technical-blog-posts, visual-and-teaching-elements).
5. Self-edit: the lint passed with zero errors; two tells rewritten (editorial-quality-gate).
6. Review: sent to technical-content-reviewer with the handoff fields. Verdict SIGN_OFF_WITH_FIXES with one Medium finding (a step that implied a project-level control blocks a call type it only counts). Fixed.
7. Hand off: front matter and modules checked against the profile; handoff note written; workboard moved to ready (publication-profile-and-handoff). Stopped before publishing.

## Completion report

- Status: PREPARED_NOT_VERIFIED
- Outcome: draft packaged; handoff note lists the author's steps in the site admin
- Piece: per-agent-budgets; format: blog post; audience: cloud architects; workboard stage: ready
- Acceptance criteria: one takeaway early (passed); every claim in the ledger (passed); lint clean (passed); code run (unverified)
- Claims: 15 verified, 1 corrected
- Checks: draft lint, passed; module validator, passed; Python snippet syntax check, passed; snippet run against a live account, not run (Level 2)
- Review: technical-content-reviewer, independent, SIGN_OFF_WITH_FIXES, one Medium finding fixed
- Approvals: publishing is Level 2; not yet granted
- Assumptions: the author publishes from the site admin
- Unverified items: the snippet was not run against a live account
- Risks: preview feature may change; followups: refresh in three months
