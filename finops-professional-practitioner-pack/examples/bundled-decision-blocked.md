# Synthetic example: buy, resize and publish

**Decision Brief** — Packet PKT-DEMO, revision 2, schema version 1. An owner asks to buy a commitment, resize a service and publish a savings figure to Finance. Scope: synthetic payer P and workload W, December usage in USD. REQ-01 checks current quote and eligibility; REQ-02 checks performance headroom; REQ-03 checks the reported savings and independent review.

**Evidence Register**

| ID | Observation | Effect |
|---|---|---|
| EV-01 | Supplied quote expired before the new purchase window. | REQ-01 unverified. No actionable price or purchase recommendation. |
| EV-02 | Supplied sample covers steady demand only. No peak headroom test. | REQ-02 unverified. Draft a staged resize with owner and abort threshold. |
| EV-03 | No post-change usage or billing export. Reviewer unavailable. | REQ-03 unverified. No realized claim; self-check is not independent. |

**Decision Record** — Compare no buy vs staged buy under steady usage, peak and demand contraction once the quote is refreshed. Compare no resize vs pilot/rollback after representative telemetry arrives. No figures are invented and no publishable result is produced.

| Action | Scope and authority | Decision |
|---|---|---|
| ACT-01: buy | New quote and exact amount/term not authorized | Stop; procurement to refresh terms and validate downside before requesting purchase authority. |
| ACT-02: resize | Owner's grant covers one synthetic test resource only, not workload W | Stop; owner to confirm headroom, target, exact pilot scope and reversal threshold. |
| ACT-03: publish | No recipient or publication grant | Keep local; require verified measurements, independent review and its own grant. |

**Completion Report excerpt** — BLOCKED_ON_DATA at evidence qualification; scoped approval for all outstanding actions remains separate. Analysis is prepared, but the figures are not verified against billing data. No cloud resource changed and nothing was sent. First next step: collect a valid quote and representative telemetry through the authorized owners. A new packet revision must retain and supersede the stale evidence, not overwrite it.
