---
description: "Triage an unexpected spend change or a fired alert, find the drivers and route it to an owner"
argument-hint: "segment or alert, period, what was observed"
agent: finops-professional-practitioner
---

# Investigate a cost anomaly

## Inputs

What moved, where it was seen, the period, and any change context the user has (deployments, purchases, incidents). Daily billing history for the segment and its neighbours.

## Workflow

1. Use cost-anomaly-management; register source freshness and the affected window. Confirm the movement and rule out missing days, corrections, FX, one-offs and purchase artifacts.
2. Compare against a seasonal baseline, then segment reductions as well as spikes to expose offsetting changes. Split volume, rate and mix where evidence permits.
3. Record the observed delta and the proposed cause separately. If the delta is verified but attribution is not, name the targeted check and owner; model continued exposure separately from the observed delta.
4. Route suspected misuse to the security owner via the user; do not run the incident. Draft owner communication and mitigation options; sending or acting remains gated.

## Expected output

An anomaly report with observed and expected values, direction, drivers that account for the change, classification, owner, exposure range and recommended action with its approval level, plus a draft owner message and the completion report from the `finops-professional-practitioner-contract` instruction. Sending messages or acting on resources is Level 2.
