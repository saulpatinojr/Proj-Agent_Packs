---
description: "Build or refresh the claim ledger for a draft and check each claim against a primary source"
argument-hint: "draft path"
agent: technical-content-producer
---

# Verify the claims in a draft

## Inputs

The draft and any author evidence the claims rest on.

## Workflow

Apply source-verification-and-citation. Extract every claim, open the primary source for each, check version, preview status and dates, test code where it is safe, give each claim a verdict and write `.content-studio/ledgers/<slug>.md`.

## Expected output

The ledger, the corrections applied to the draft, and the completion report from the `technical-content-producer-contract` instruction, with the contract's fallback sentence when a claim stays unverified.
