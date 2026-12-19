---
description: "Find, classify and prioritize usage optimization opportunities and plan their safe execution"
argument-hint: "scope, utilization data available, constraints"
agent: finops-professional-practitioner
---

# Find optimization opportunities

## Inputs

The billing scope, resource-level billing data for at least 30 days, utilization metrics covering business peaks, ownership data and constraints such as service-level objectives, retention rules and change windows.

## Workflow

1. Use workload-optimization to join billing, telemetry and ownership with coverage across peaks; require at least two independent candidate signals. Record exemptions and do not infer idle from missing monitoring.
2. Compare no change, staged change, peak and rollback/failure against SLO, retention and carbon constraints. For commitment-coupled resources use rate-optimization to distinguish reduced usage from avoided charges.
3. Rank candidates by net impact, confidence, reversibility and effort. Provide notice, dependency checks, backup or tested recovery and a measurement plan with guardrail metrics.
4. Review material savings independently. Make each resize, schedule, retag or deletion its own Level 2 action. Measure post-change against a day-normalized baseline before crediting realized savings.

## Expected output

An optimization inventory, execution plans for the owners, a realized-savings tracking plan with day-normalized baselines, and the completion report from the `finops-professional-practitioner-contract` instruction. Every change to resources is Level 2.
