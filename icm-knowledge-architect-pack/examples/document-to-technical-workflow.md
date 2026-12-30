# Worked example: a talk transcript and vault notes become a technical handoff for the engineering fleet

Synthetic scenario. Names, file paths, and figures are illustrative.

Prompt used: `document-to-technical.prompt.md`.

## Request

"Here's the transcript of my conference talk on the home-lab backup setup, plus three vault notes. I want the backup checks automated. Turn this into something the engineering fleet can build from."

Direction: document to technical. The vault notes are sources to read, not a restructure task — nothing in the vault is moved, renamed, enrolled, or synced (`vault-and-second-brain-structure`).

## Extraction

`document-to-technical-translation`, keeping the three lists apart:

**Requirements (stated in the sources)**
- A nightly check that both NAS targets received the day's backup (talk transcript, 14:20).
- An alert when a check fails, delivered the same way the existing home alerts are delivered (vault note `backup-wishes.md`).

**Inferred (labelled inferred, for the owner to confirm)**
- The check should also cover the off-site copy — the talk describes it as "the one that actually saves you," but never asks for it to be checked.

**Decisions already made**
- No new dashboard; results go where the existing home status already lives (vault note `backup-wishes.md`).

**Open questions / gaps for the technical owner**
- What counts as "received" — file presence, size, or a restore test? The sources do not say. Not filled with a default.
- Which systems the automation may touch, and what it may change versus only report. Not stated in the sources; this decides the risk class, so it is asked, not assumed.

## Packaging

`icm-handoff-and-decision-packets`:

- **SOURCE** — the transcript (with timestamps) and the three vault notes, each with its evidence label.
- **STRUCTURE** — a two-stage ICM pipeline sketch for the build work (check, then alert), offered as a proposal, not a workspace built in Saul's systems.
- **DECISION** — inferred off-site coverage recorded as a proposal for the owner, not a requirement.
- **HANDOFF** — to the fleet workflow orchestrator for routing to the owning specialist, with the two gap questions at the top and acceptance criteria taken only from the stated requirements. The packet carries the work to the engineering fleet; the owning specialists own the technical calls from here.

## Completion report (summary form)

Scope: one transcript, three vault notes, one handoff packet. Direction: document to technical. Checks run: extraction traced line-by-line to source locations; every requirement above names its source. Checks not run: no inspection of the actual backup systems — the packet describes what Saul's material asks for, labelled accordingly. Unresolved risks: the two gap questions block execution until the technical owner closes them. Next safe action: the fleet workflow orchestrator routes the packet; Saul answers the "received" definition if the specialists escalate it.
