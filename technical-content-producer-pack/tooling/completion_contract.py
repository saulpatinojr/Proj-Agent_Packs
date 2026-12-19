"""Validate a completion report for the Technical Content Producer pack against its contract.

The report is a local JSON evidence index the agent may write at `.content-studio/completion.json`. This checks its
shape and the contract's rules (for example that VERIFIED_COMPLETE needs every claim settled and a sign-off with the
fixes applied). It cannot check that the claims are true.

Usage: python tooling/completion_contract.py <completion.json>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

STATUSES = ["VERIFIED_COMPLETE", "PREPARED_NOT_VERIFIED", "CHANGES_REQUIRED", "BLOCKED_ON_APPROVAL", "BLOCKED_ON_SOURCES"]
REQUIRED = ["outcome", "piece", "format", "audience", "workboard_stage", "acceptance_criteria", "claims", "sources",
            "checks", "review", "approvals", "assumptions", "unverified", "risks", "followups"]
CRITERION_STATUSES = ["passed", "failed", "unverified"]
CLAIM_VERDICTS = ["verified", "corrected", "opinion", "cut", "unverified"]
CHECK_FIELDS = ["name", "method", "observed", "status", "evidence"]
CHECK_STATUSES = ["passed", "failed", "not_run"]
REVIEW_VERDICTS = ["SIGN_OFF", "SIGN_OFF_WITH_FIXES", "CHANGES_REQUIRED"]
# A review with no verdict yet, or none needed: profiles, workboards and content plans are not published.
REVIEW_STATES = ["pending", "not_required"]
UNPUBLISHED_FORMATS = ["voice profile", "publication profile", "workboard", "content plan"]
REVIEW_FIELDS = ["reviewer", "independent", "verdict", "findings"]
SEVERITIES = ["Blocker", "High", "Medium", "Low", "Note"]
FALLBACK = "The draft is prepared, but these claims are not verified against a primary source."


def validate_completion(report: object) -> list[str]:
    """Return the names of the contract rules the report breaks; an empty list means it conforms."""
    if not isinstance(report, dict):
        return ["report_not_object"]
    errors: list[str] = []
    status = report.get("status")
    if status not in STATUSES:
        errors.append("status_invalid")
    errors += [f"missing_{field}" for field in REQUIRED if field not in report]

    criteria = report.get("acceptance_criteria") or []
    if not isinstance(criteria, list) or any(not isinstance(c, dict) or c.get("status") not in CRITERION_STATUSES for c in criteria):
        errors.append("criteria_invalid")
        criteria = []
    claims = report.get("claims") or []
    if not isinstance(claims, list) or any(not isinstance(c, dict) or c.get("verdict") not in CLAIM_VERDICTS for c in claims):
        errors.append("claims_invalid")
        claims = []
    checks = report.get("checks") or []
    if not isinstance(checks, list) or any(not isinstance(c, dict) or any(f not in c for f in CHECK_FIELDS)
                                           or c.get("status") not in CHECK_STATUSES for c in checks):
        errors.append("checks_invalid")
        checks = []
    review = report.get("review")
    if not isinstance(review, dict) or any(f not in review for f in REVIEW_FIELDS) \
            or review.get("verdict") not in REVIEW_VERDICTS + REVIEW_STATES:
        errors.append("review_invalid")
        review = {}
    if review.get("verdict") == "not_required" and report.get("format") not in UNPUBLISHED_FORMATS:
        errors.append("review_required_for_published_formats")
    findings = review.get("findings") or []
    if not isinstance(findings, list) or any(not isinstance(f, dict) or f.get("severity") not in SEVERITIES
                                             or f.get("resolution") not in ("fixed", "declined", "open") for f in findings):
        errors.append("findings_invalid")
        findings = []

    must_fix = [f for f in findings if f.get("severity") in ("Blocker", "High") or f.get("blocking") is True]
    unverified_claims = [c for c in claims if c.get("verdict") == "unverified"]
    if unverified_claims and FALLBACK not in str(report.get("summary", "")):
        errors.append("fallback_missing")
    if status == "VERIFIED_COMPLETE":
        if not criteria or any(c.get("status") != "passed" for c in criteria):
            errors.append("verified_requires_all_criteria_passed")
        if unverified_claims:
            errors.append("verified_requires_no_unverified_claim")
        if not checks or any(c.get("status") != "passed" for c in checks):
            errors.append("verified_requires_executed_passing_checks")
        if review.get("verdict") not in ("SIGN_OFF", "SIGN_OFF_WITH_FIXES", "not_required"):
            errors.append("verified_requires_sign_off")
        if any(f.get("resolution") == "open" for f in findings):
            errors.append("verified_requires_findings_resolved")
        if any(f.get("resolution") != "fixed" for f in must_fix):
            errors.append("verified_requires_blocking_findings_fixed")
        if report.get("unverified"):
            errors.append("verified_requires_empty_unverified")
    failed_gate = any(c.get("status") == "failed" for c in criteria) or any(c.get("status") == "failed" for c in checks)
    if status == "CHANGES_REQUIRED" and review.get("verdict") == "SIGN_OFF" and not must_fix and not failed_gate:
        errors.append("changes_required_without_cause")
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        report = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        print(json.dumps({"valid": False, "errors": ["report_unreadable"]}))
        return 1
    errors = validate_completion(report)
    print(json.dumps({"valid": not errors, "errors": errors}))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
