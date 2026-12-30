# Worked example: an Azure architecture handoff becomes an HCW draft article

Synthetic scenario. Names, file paths, and figures are illustrative; no real HCW content is used.

Prompt used: `technical-to-document.prompt.md`.

## Request

"The Azure landing-zone handoff from the owning cloud specialist is done. Turn it into a draft HCW article for cloud architects who run small Azure estates. Draft only — I'll decide about publishing."

Direction: technical to document. The technical work belongs to the owning cloud specialist for Azure; this work packages and translates it. Captain Marvel does not re-decide the architecture.

## Source inventory and evidence

`evidence-and-source-traceability` runs first, against the handoff packet the owning cloud specialist delivered:

| Claim the article wants to make | Source | Evidence label |
| --- | --- | --- |
| The design uses one management group per environment tier | Handoff `TOPOLOGY` artefact, section 2 | observed |
| Monthly platform cost estimate of $1,140 | Handoff `CONSTRAINTS` artefact, marked as an estimate from list prices | observed (as an estimate) |
| "This pattern scales to regulated industries" | Nothing in the handoff | not-verified — dropped from the draft, flagged in DECISION |
| Migration cutover took a weekend | Saul's spoken summary, not in the handoff | not-verified — carried as Saul's account, labelled as such, not stated as a measured fact |

## Translation

`technical-to-document-translation`: shape chosen is an explanation article (why the pattern fits a small estate, how the pieces fit together), not a how-to — the handoff contains no tested step-by-step procedure, and inventing one would upgrade a design into instructions. Technical terms (management group, landing zone, policy assignment) are kept and explained once. Numbers are copied exactly from `CONSTRAINTS`, with the estimate labelled an estimate. The trade-off the owning cloud specialist recorded — extra policy overhead in exchange for a smaller blast radius — is kept in the article, not smoothed away.

## Handoff out

`icm-handoff-and-decision-packets`:

- **SOURCE** — the owning cloud specialist's handoff packet, its date, and the table above.
- **STRUCTURE** — article outline mapped to handoff sections, so the HCW editor can trace any paragraph back to its technical origin.
- **DECISION** — explanation over how-to (reason recorded); the regulated-industries claim dropped (no source); publication not requested and not performed.
- **HANDOFF** — to the HCW editor for edit, with one technical-accuracy question routed back to the owning cloud specialist (whether the cost estimate may be quoted publicly). The draft sits in HCW drafts, untouched by any publish step.

## Completion report (summary form)

Scope: one handoff packet, one draft article. Direction: technical to document, audience cloud architects with small Azure estates. Checks run: claim check against the handoff (4 claims — 2 observed, 2 not-verified and handled as above). Checks not run: no live Azure verification — the article reports a design, and says so. Unresolved risks: the public-quotation question for the owning cloud specialist. Next safe action: the HCW editor edits; Saul decides on publishing.
