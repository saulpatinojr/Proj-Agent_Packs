---
name: source-verification-and-citation
description: Build a claim ledger for a technical piece, verify each claim against a primary source such as official documentation, a specification, source code, release notes or the author's own test output, check versions, preview status and dates, run code snippets where it is safe, and cite sources so readers can check them. Use when a draft makes technical or factual claims, contains code or commands, cites numbers, describes a preview or new feature, or must pass an independent review.
---

# Source Verification and Citation

## Purpose and activation

Make every claim in a piece something a reader can check. Technical readers stop trusting an author after one wrong flag name or one outdated limit. The ledger is the evidence behind the piece and what the reviewer audits.

Activate for: any draft with technical claims, code, commands, numbers, limits, prices, dates, version or preview statements; "fact-check this"; "cite your sources"; a reviewer finding about an unsupported claim.

## Scope and exclusions

In scope: extracting claims, finding and reading primary sources, recording what each source says, checking versions and dates, testing snippets in a scratch folder, labelling opinion, and writing citations.

Out of scope: running code against a real account or tenant (Level 2); legal, medical or financial claims beyond quoting an official source; claims about private individuals.

## Required inputs

- The draft or outline.
- The topic's official documentation set and any source repository.
- The author's own evidence when a claim rests on experience: test output, screenshots, notes. The author supplies it; never invent it.

## Dependencies and tools

The template `claim-ledger-template.md` in this skill folder. Web access for public primary sources. A local shell for syntax checks and safe snippets, with no cloud credentials. A documentation search tool or MCP server when the user already has one.

## Workflow

1. Extract claims. A claim is any statement a reader could prove wrong: a name, flag, field, limit, default, price, date, version, behaviour, status code, ordering, compatibility or "only" or "always" statement. Code blocks are claims line by line.
2. Rank sources: official documentation, specification or API reference, source code, official release notes or changelog, the vendor's official samples, then the author's own test output. Blogs, forums and videos are leads, never the source of record.
3. For each claim, open the source page itself, not a search snippet. Record the URL, the page title, the date read and the sentence or line that supports the claim, in your own words or a short quote.
4. Check freshness: preview or general availability, API or tool version, region or tier limits, and the page's last update date when shown. A preview feature is labelled preview in the draft.
5. Test code where it is safe: syntax check, a dry run, or a run in a scratch folder with fake values. Record the command and observed output. Code that needs a real account is marked untested unless the author supplies output.
6. Give each claim a verdict: verified, corrected (the draft changed to match the source), opinion (rewritten as the author's view), cut, or unverified.
7. Cite: link primary sources inline or in a sources section as the publication profile requires; one link per distinct source, with descriptive link text.
8. Write the ledger to `.content-studio/ledgers/<slug>.md`.

## Output

- The claim ledger with claim, location in the draft, source, date read, evidence, verdict and notes.
- Draft corrections for every corrected claim.
- A sources section or inline citations in the draft.

## Validation

- Every claim in the draft appears in the ledger.
- Every verified claim has a primary source that was opened, with the date read.
- Preview features are labelled in the draft.
- Every code block is tested, or marked untested with the reason.
- No unverified claim remains in a piece marked ready.

## Failure handling and escalation

- No primary source exists: cut the claim, or rewrite it as the author's opinion or experience with the author's evidence.
- Sources disagree: prefer the most recent official page, state the conflict in the ledger, and ask the author when it changes the piece.
- A page will not load or turns the tool away: try the official documentation's other pages or the source repository; never use a copy, cache or mirror; mark unverified if nothing else holds it.
- Code needs a real account: ask the author for output from their own environment or mark it untested.

## Permissions and guardrails

Level 0 to read sources, Level 1 to write the ledger and run local checks. Running code against a real cloud account, subscription or tenant is Level 2. Never paste unpublished draft text into a search engine or external tool; search with the claim's technical terms. Never record secrets, identifiers or client names in the ledger.

## Workflow connection

Runs in the producer's SOURCE step and again after review corrections. Its ledger moves a piece to drafting on the workboard. independent-content-review audits the ledger. When a claim stays unverified, the contract's fallback sentence goes in the completion report.
