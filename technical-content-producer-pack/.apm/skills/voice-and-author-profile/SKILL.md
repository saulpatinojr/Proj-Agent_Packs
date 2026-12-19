---
name: voice-and-author-profile
description: Capture how an author writes and who the author is to the reader, from the author's own samples and words, into a voice profile that drafts and reviews can be checked against; then apply it so content reads like the author and not like a language model. Use when starting content work for an author, when a draft sounds generic or machine-written, when the author corrects tone, or when a reviewer must judge whether a piece matches the author's voice.
---

# Voice and Author Profile

## Purpose and activation

Make every piece sound like the author wrote it on a good day. The profile records three things: how the author writes (voice), who the author is to the reader (positioning), and what the author is trying to build with their content (strategy). Drafts are written against it and reviewers check against it.

Activate for: "write it in my voice", "this sounds like AI", "learn how I write", "here are some of my posts", a missing `.content-studio/voice-profile.md`, or a correction such as "I never say that".

## Scope and exclusions

In scope: reading the author's samples, extracting observable patterns, writing and updating the profile, applying it while drafting, and checking a draft against it.

Out of scope: guessing personality traits, diagnoses or private matters; imitating a real person other than the author; copying a sample's sentences into new pieces. A profile describes how the author writes, never whether the author writes well.

## Required inputs

- Five to ten samples the author wrote alone and is happy with: published posts, talks, emails to peers, a transcript of the author speaking. Mixed formats are better than one format.
- The author's own statements about voice and goals, quoted as given ("must not sound like AI", "I teach architects").
- What the author does not want: phrases, formats, topics.
- The publication profile, when it exists, so voice rules and site rules do not conflict.

## Dependencies and tools

File reading in the content workspace. The template `voice-profile-template.md` in this skill folder. No web access is needed and none should be used to research the author as a person.

## Workflow

### Build or refresh the profile

1. Read every sample fully before writing anything. Note the source file of each observation.
2. Voice: record sentence length and rhythm, person (I, we, you), contractions, how sections open, how technical terms are introduced, humour and where it appears, how the author handles uncertainty, signature moves (for example a whiteboard framing, a myth then the fix, a war story), and words the author uses that most writers do not. Quote short phrases as evidence.
3. Positioning: who the author is to the reader (peer, teacher, field guide), years and areas of experience the author states, credentials the author names publicly, and the role the author wants to grow into. Use only what the author wrote or said.
4. Audience: who reads, what they already know, what they need from the author that they cannot get from official documentation.
5. Strategy: the content pillars the samples and the author's words point to, the reader takeaway the author aims for, and what success looks like to the author (teaching reputation, leads, community).
6. Rules: "always" and "never" lists, each quoting its source (the author's words or a repeated pattern across three or more samples). Pattern-based rules are marked `(inferred)` until the author confirms them.
7. Write the profile from the template, then show the author a five-line summary and the inferred rules for confirmation. Record corrections as rules in the author's words.

### Apply the profile while drafting

1. Before writing, reread the voice section and two samples of the same format.
2. Open the way the author opens. Explain the way the author explains. Use the author's level of formality and humour, not a default.
3. After drafting, run the voice check: read three paragraphs next to a sample; any sentence the author would not say out loud is rewritten.

## Output

- `.content-studio/voice-profile.md` built from the template, with a sources list and dated changes.
- A short confirmation summary for the author with the inferred rules to confirm or reject.
- For a draft check: a list of sentences that break the profile, each with the rule and a rewrite.

## Validation

- Every rule cites a sample or the author's own words.
- No rule describes character, health, money, family or other people.
- At least three samples were read, and the formats covered are listed.
- Inferred rules are marked until confirmed.

## Failure handling and escalation

- Fewer than three samples: build a provisional profile, mark every rule inferred, and ask for more samples or a short recorded talk transcript.
- Samples were edited by others or generated: ask which ones the author wrote alone and use only those.
- The author's stated rule conflicts with the samples: follow the stated rule and note the difference.
- The voice rules conflict with the publication profile: the publication profile wins on format, the voice profile wins on wording; record the decision.

## Permissions and guardrails

Level 0 to read samples, Level 1 to write the profile. Installed alone, this skill only reads and writes files in the content workspace. Never send samples or the profile to an external service. Never research the author's private life.

## Workflow connection

Every format skill reads this profile before drafting. editorial-quality-gate runs the voice check against it. independent-content-review judges voice against it. content-strategy-and-workboard uses its strategy and pillars.
