---
description: "Analyze cloud spend for a period and write an audience-ready narrative with top movers and labelled figures"
argument-hint: "period, billing scope, audience (finance, engineering or leadership)"
agent: finops-professional-practitioner
---

# Analyze cloud spend

## Inputs

The period, the billing scope, the audience and the decision the analysis supports. Locate the billing data the user pointed to and read its metadata before asking for anything; ask only for scope that changes the answer.

## Workflow

1. Frame the FinOps Decision Packet in focus-billing-data-analysis: comparable windows, payer and consumption scope, currency, audience and decision.
2. Qualify the export for coverage, corrections, purchases and allocation freshness. Reconcile invoice BilledCost independently of the EffectiveCost usage trend; do not silently substitute a console estimate.
3. Bridge baseline to current: normalize days, break out one-offs, then explain net and offsetting movers by owner. Separate volume, rate and mix where supported; keep unexplained residual visible and qualify causal hypotheses.
4. Rerun a narrow headline slice, attach evidence and request independent review for the audience gate. Missing export blocks quantified conclusions; draft the query and smallest input request. Verify and authorize distribution separately.

## Expected output

A narrative led by the changes and their drivers, a top-movers table, every figure labelled with cost column, filters, period and currency, the data-health summary, the reconciliation result, owners for any follow-up, and the completion report from the `finops-professional-practitioner-contract` instruction. Distributing the narrative is a Level 2 action.
