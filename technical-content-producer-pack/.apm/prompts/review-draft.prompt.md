---
description: "Get an independent third-party review and sign-off verdict on a draft before it is published"
argument-hint: "draft path, ledger path"
agent: technical-content-producer
---

# Review a draft

## Inputs

The draft, its ledger, the voice and publication profiles, the reader, the takeaway and the acceptance criteria. For a second look, the earlier review and the changes.

## Workflow

Send the review request fields from the contract to technical-content-reviewer, which applies independent-content-review. Store the report at `.content-studio/reviews/<slug>.md`, apply every blocking correction, record each finding as fixed or declined, and ask for a second look after Blocker or High fixes.

## Expected output

The review report with the per-claim table, findings and verdict, the corrected draft, the updated workboard and the completion report from the `technical-content-producer-contract` instruction.
