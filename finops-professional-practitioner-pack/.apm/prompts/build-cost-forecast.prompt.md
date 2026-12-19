---
description: "Build or refresh a driver-based cloud cost forecast or budget with scenarios and a backtest"
argument-hint: "scope, horizon, drivers available, Finance calendar"
agent: finops-professional-practitioner
---

# Build a cost forecast

## Inputs

The scope and horizon, cost history split by pricing category and charge frequency, business drivers from an authoritative system, known events and the granularity Finance needs.

## Workflow

1. Use forecasting-and-unit-economics. Freeze the reconciled history, driver and price snapshots; distinguish actuals, forecast and budget targets.
2. Split committed, recurring, variable and one-time cost. Model usage as volume times unit cost, normalize run rate per day and layer events once. Compare no-change, expected, peak and downside; show sensitivities and the demand/rate assumptions that drive them.
3. Agree the held-out window, metric and threshold before scoring. Compare error and bias against a naive baseline without looking ahead. Record the observed result; missing history, denominators or an agreed threshold keeps the affected check unverified. An agreed-threshold miss is a failed required check: report CHANGES_REQUIRED and keep that candidate out of decision use, including budgeting, until a corrected model passes a held-out rerun or a separately validated fallback is available. Preserve the failure alongside the new result. Label scenario ranges as such unless statistical intervals are calibrated.
4. After the backtest gate passes, record a refresh owner, variance triggers and proposed budgets at accountable scopes; obtain independent review of the exact revision before Finance use. Creating a budget is separate from publishing the forecast.

## Expected output

The forecast with drivers, assumptions, scenarios, intervals and backtest error, a variance explanation if refreshing, any budget proposal with owners, and the completion report from the `finops-professional-practitioner-contract` instruction. Publishing into Finance systems is Level 2.
