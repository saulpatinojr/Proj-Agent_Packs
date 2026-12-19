---
name: podcast-transcripts
description: Produce podcast episodes as text only, either by writing an episode as a speaker-labelled transcript script for the author and clearly generic co-hosts, or by cleaning a recorded episode's raw transcript into an accurate, readable transcript with speaker labels, timestamps and show notes, without ever inventing what a real person said. Use when the author asks for a podcast episode, episode script, transcript, transcript cleanup, show notes or chapter markers.
---

# Podcast Transcripts

## Purpose and activation

Deliver podcast content as text: a script the author can record, or a clean transcript of a recording. This pack produces no audio.

Activate for: "write a podcast episode", "episode script", "clean up this transcript", "show notes", "chapters", a workboard row with format podcast.

## Scope and exclusions

In scope: written episodes as transcripts, cleaning recorded transcripts (verbatim or clean verbatim), speaker labels, timestamps, chapter markers, show notes with links.

Out of scope: audio or voice generation; impersonating a real guest or public figure; adding statements to a guest's transcript; editing a guest's words so they mean something different.

## Required inputs

- For a written episode: the topic from the workboard, the takeaway, the episode length in minutes, the cast (the author plus generic or clearly fictional co-hosts), the voice profile.
- For a cleanup: the raw transcript file, the speaker names as the author gives them, the style (verbatim or clean verbatim), and whether guests consented to publication as the author confirms.

## Dependencies and tools

source-verification-and-citation for technical claims made in the episode; the publication profile for transcript layout; voice-and-author-profile for the author's lines.

## Workflow

### Written episode

1. Plan segments for the length (about 140 to 160 spoken words a minute): cold open, intro, two or three segments, a recap, the close.
2. Write the author's lines in the author's spoken voice: shorter sentences than a post, signposting, one idea per turn.
3. Write co-host lines as a generic voice (for example "Co-host") whose role is to ask the reader's questions and push back. Never give a co-host the name or persona of a real person.
4. Mark every technical claim and add it to the ledger.
5. Format: `SPEAKER: line`, segment headings, estimated timestamps, and production notes in brackets.
6. Add show notes: summary, chapters, links to sources.

### Recorded transcript cleanup

1. Keep meaning exact. Clean verbatim removes fillers, false starts and repeated words; verbatim keeps them. Never add, reorder or reword a guest's statement beyond that.
2. Fix speaker labels using the names the author gives; mark unclear audio as `[inaudible hh:mm:ss]` rather than guessing.
3. Correct technical terms only when the speaker plainly said the correct term; otherwise mark `[term unclear]`.
4. Add timestamps at speaker changes or every 30 to 60 seconds, chapters at topic changes, and show notes.
5. Flag anything that looks confidential or personal (client names, internal plans, someone's private details) for the author to decide before publishing.

## Output

- A transcript file with front matter, speaker labels, timestamps and chapters.
- Show notes with links.
- Ledger entries for technical claims; a list of flagged passages for cleanups.

## Validation

- Written episode: length within 10 percent of the target; no real person's name on a fictional line.
- Cleanup: a spot check of five passages against the raw transcript shows meaning unchanged; every unclear passage marked, not guessed.
- Technical claims are in the ledger.

## Failure handling and escalation

- Guest consent is unknown: prepare the transcript but mark publication as blocked until the author confirms consent.
- The raw transcript is too poor to clean faithfully: return the problem sections with timestamps and ask for the audio to be re-transcribed.
- A guest made a factual error: leave the words as spoken and add an editor's note with the correct, sourced fact if the author agrees.

## Permissions and guardrails

Level 1 for drafts. Installed alone, never publish, upload to a podcast host or contact a guest. Never put words in a real person's mouth.

## Workflow connection

Drafting skill in the producer's DRAFT step. content-repurposing can turn a blog post into an episode script. independent-content-review checks attribution and accuracy before handoff.
