---
description: "Check billing data health and reconcile it to invoices, or plan a FOCUS parallel run"
argument-hint: "data source, billing period, invoice totals if available"
agent: finops-professional-practitioner
---

# Reconcile billing data

## Inputs

The dataset and its schema, billing period and expected scopes/currencies, issued invoices and the agreed comparison perimeter. Console totals are optional controls, not invoice evidence. For a FOCUS migration, supply the legacy export and affected consumers.

## Workflow

1. Apply focus-billing-data-analysis. Pin the export and invoice revisions; check expected accounts, days, duplicates, currency and correction coverage before calculating.
2. Sum BilledCost or its mapped native equivalent at issuer/billing scope, InvoiceId and currency without dropping applicable adjustments. Without row-level InvoiceId, allow a legacy aggregate tie-out only with a documented one-to-one mapping from issuer, account, billing period, currency and full charge perimeter to a single issued invoice. Record both snapshots, the issued invoice reference and evidence of perimeter and uniqueness; a matching total alone is insufficient. Ambiguous, multiple-invoice or console-only comparisons are account controls, not invoice tie-outs. Report unmatched keys, residuals and the agreed tolerance.
3. Separate not issued, unavailable and mismatched invoices. Explain EffectiveCost divergence without using it to force a tie-out; rerun a scoped slice and do not mask unexplained differences.
4. For migration, compare legacy/new consumers in parallel and specify cutover checks and rollback. Keep export or pipeline changes distinct from local analysis.

## Expected output

A data-health report, a reconciliation table with expected, observed and difference per invoice, explained divergences, open gaps with likely causes and owners, and the completion report from the `finops-professional-practitioner-contract` instruction. Changing exports or pipelines is a Level 2 action.
