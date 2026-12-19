---
name: independent-content-review
description: Review a technical content draft as an independent third party, checking each claim against its primary source, code and commands for correctness and safety, voice against the author's profile, format against the publication profile, and integrity, disclosure, privacy and copyright, then return located findings with severities and one sign-off verdict. Use when a draft needs a third-party check or sign-off before publishing, when the author asks for a fact-check or technical review, or when a piece returns from corrections for a second look.
---

# Independent Content Review

## Purpose and activation

Give the author a sign-off they can rely on, from a reviewer who did not write the piece. The review is the gate between ready and in review on the workboard.

Activate for: "get a third party to validate this", "review before I publish", "fact-check", "technical review", "sign off on this", a piece moving to in review, a second look after corrections.

## Scope and exclusions

In scope: claims, code, voice, format, integrity, disclosure, privacy and copyright; the per-claim table; findings; the verdict; a second look after fixes.

Out of scope: rewriting the piece (the reviewer proposes corrections, the producer applies them); publishing; contacting vendors or sources.

## Required inputs

- The draft, its ledger, the voice profile and the publication profile, by path.
- The reader, the takeaway and the acceptance criteria.
- For a second look: the earlier review and the list of changes.

## Dependencies and tools

`review-rubric.md` in this skill folder. Web access to open public primary sources. When used by the read-only reviewer agent, no editing tools and no shell.

## Workflow

1. Read the piece once as the target reader, without the ledger. Note where you stopped trusting it.
2. Claims: for each ledger row, open the source and confirm it says what the draft says, with current version, preview status and dates. Find claims in the draft that are missing from the ledger. Search the web only with a claim's technical terms.
3. Code and commands: check syntax, names, flags and parameters against the reference; flag anything destructive, insecure or costly to run as written.
4. Voice: compare with the profile's rules and samples; list sentences that break it and AI tells from the quality gate's catalog.
5. Format: front matter, structure, modules, limits and banned phrases against the publication profile.
6. Integrity: no invented quotes, results, testimonials or reviews; real people's words only from their own record; disclosure present where any interest exists; opinions owned; no copied text beyond short attributed quotes; generic example names; no secrets, identifiers, client names or personal data.
7. Grade each finding with the rubric and decide the verdict: SIGN_OFF when no finding blocks and nothing material is unverified; SIGN_OFF_WITH_FIXES when only Medium, Low or Note findings remain and each has an exact correction; CHANGES_REQUIRED when any Blocker or High finding exists or a material claim is unverified.
8. Write the review: the per-claim table, findings, verdict, what could not be verified and the source that would settle it, and a dated sign-off block.

## Output

- A review report with a per-claim table, findings (severity, location, evidence, impact, correction, blocking), the verdict and a sign-off block. The producer stores it at `.content-studio/reviews/<slug>.md`.

## Validation

- Every claim in the draft has a row and a verdict.
- Every finding is located and has a correction.
- The verdict follows the rubric.
- The reviewer edited nothing.

## Failure handling and escalation

- A source cannot be opened: the claim is unverified; name the source that would settle it.
- The ledger is missing: review the draft's claims directly and make the missing ledger a High finding.
- The reviewer wrote or co-wrote the piece: say the review is not independent and recommend a human reviewer.

## Permissions and guardrails

Level 0. Installed alone, this skill only reads and reports. The reviewer never edits, publishes, contacts anyone or pastes draft text into external tools.

## Workflow connection

Run by technical-content-reviewer at the producer's REVIEW step and again after Blocker or High fixes. Its verdict moves the piece to ready on content-strategy-and-workboard; publication-profile-and-handoff requires it before a handoff.
