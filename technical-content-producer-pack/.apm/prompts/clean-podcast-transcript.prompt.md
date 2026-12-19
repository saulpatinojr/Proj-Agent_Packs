---
description: "Clean a recorded episode's raw transcript into an accurate, readable transcript with chapters and show notes"
argument-hint: "raw transcript file, speaker names, verbatim or clean verbatim, guest consent"
agent: technical-content-producer
---

# Clean a recorded podcast transcript

## Inputs

The raw transcript, the speaker names as the author gives them, the style (verbatim or clean verbatim) and whether guests agreed to publication.

## Workflow

Apply podcast-transcripts (recorded transcript cleanup). Keep meaning exact, fix labels, mark unclear audio instead of guessing, add timestamps, chapters and show notes, and flag confidential or personal passages for the author. Spot-check five passages against the raw file.

## Expected output

The clean transcript, show notes, the list of flagged passages and the completion report from the `technical-content-producer-contract` instruction. Publication is blocked until the author confirms guest consent.
