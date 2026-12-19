---
description: "Estimate the cost of a proposed workload, architecture alternative or migration before it is built"
argument-hint: "design or diff, expected load, regions, availability target"
agent: finops-professional-practitioner
---

# Estimate workload cost

## Inputs

The proposed design or change, the usage profile at steady state and peak, data volumes and growth, regions and availability targets, and any commitments or negotiated rates that apply.

## Workflow

1. Apply forecasting-and-unit-economics and workload-optimization. Set functional equivalence and availability constraints; register volume, region, units, rate eligibility and official price dates.
2. Price current/no change, expected, peak and failure (e.g., failover or prolonged migration overlap). Include transfers, storage growth, telemetry, support, licenses and any managed-service premium. Compare alternatives at meaningful load steps, such as 1x/10x/100x if relevant.
3. Separate observed baseline from modeled paths and public from applicable effective rates. Test the largest drivers, include a migration exit date and keep stale or missing prices unpriced. Do not assume a commitment or discount is approved.
4. Draft a decision with trade-offs and a safe revisit point; route material estimates for independent review under the contract.

## Expected output

An estimate table by service category with low, expected and high scenarios (percentiles only if supported by a calibrated model), alternatives with cost, speed, quality and carbon trade-offs, unpriced drivers, and the completion report from the `finops-professional-practitioner-contract` instruction.
