# Agent inventory

| Agent | User-invocable | Role | Declared intent | Preloaded skills |
|---|---|---|---|---|
| technical-content-producer | yes | Plans, sources, drafts, self-edits and packages every content format; owns the piece and the completion report | delegate, edit, read, shell, web | none |
| technical-content-reviewer | no | Independent third-party review of claims, code, voice, format, integrity and disclosure; returns findings and a sign-off verdict | read, web | independent-content-review |

## Why one specialist

A separate reviewer gives the author what a self-review cannot: a check by an agent that did not write the piece, with no tools to change it. It is the "third party" the workflow requires before a piece is marked ready. Every other part of the work (voice, planning, drafting by format, verification, publication packaging) shares the producer's context, so splitting it into more agents would add handoffs without adding independence or a different permission set.

## Activation and return

- The producer delegates before any piece moves to ready, after Blocker or High fixes, and whenever the author asks for a third-party check.
- Inputs and return format are defined in the contract instruction and in HANDOFF_CONTRACT.md.
- If delegation is unavailable, the producer runs the same review in a fresh pass and reports it as not independent.
