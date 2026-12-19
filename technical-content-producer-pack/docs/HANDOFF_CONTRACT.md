# Handoff contract

The binding text is in the always-on contract instruction. This page explains it for people.

## Producer to reviewer

| Field | Content |
|---|---|
| slug and format | The piece's workboard slug and format |
| draft | Path to the draft |
| ledger | Path to `.content-studio/ledgers/<slug>.md` |
| profiles | Paths to the voice profile and publication profile |
| reader and takeaway | Who the piece is for and the one thing they should leave with |
| acceptance criteria | What the piece must achieve, each checkable |
| changes | For a second look: the earlier review and what changed |
| prohibited | Edits, publishing, contacting anyone, pasting draft text into searches |
| approval state | The current approval level of the next step |

## Reviewer to producer

- A per-claim table: claim, source, verdict (verified, corrected, opinion, cut, unverified).
- Findings: severity, location, evidence, impact, correction, blocking flag.
- One verdict: SIGN_OFF, SIGN_OFF_WITH_FIXES or CHANGES_REQUIRED.
- What could not be verified and the source that would settle it.
- A dated sign-off block naming the reviewer and whether the review was independent.

## After the review

The producer applies every blocking correction, records each finding as fixed or declined with a reason, stores the report at `.content-studio/reviews/<slug>.md`, and asks for a second look when a Blocker or High fix changed the substance. A human reviewer can use the same rubric; their report goes in the same file.
