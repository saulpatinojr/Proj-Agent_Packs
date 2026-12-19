# Completion report

The producer may save the report as JSON at `.content-studio/completion.json` so `hooks/post-content-draft.sh` can check it. Fields and rules come from the contract instruction.

```json
{
  "status": "<VERIFIED_COMPLETE | PREPARED_NOT_VERIFIED | CHANGES_REQUIRED | BLOCKED_ON_APPROVAL | BLOCKED_ON_SOURCES>",
  "summary": "<one paragraph; include the fallback sentence when any claim is unverified>",
  "outcome": "<what exists now>",
  "piece": "<slug>",
  "format": "<blog post | editorial | review | newsletter | podcast transcript | voice profile | publication profile | workboard | content plan>",
  "audience": "<reader>",
  "workboard_stage": "<stage>",
  "acceptance_criteria": [{"criterion": "<text>", "status": "<passed | failed | unverified>"}],
  "claims": [{"claim": "<text>", "verdict": "<verified | corrected | opinion | cut | unverified>", "source": "<URL>"}],
  "sources": ["<URL>"],
  "checks": [{"name": "<check>", "method": "<how>", "observed": "<result>", "status": "<passed | failed | not_run>", "evidence": "<where>"}],
  "review": {"reviewer": "<agent or person>", "independent": true, "verdict": "<SIGN_OFF | SIGN_OFF_WITH_FIXES | CHANGES_REQUIRED | pending | not_required>",
             "findings": [{"severity": "<Blocker | High | Medium | Low | Note>", "blocking": false, "resolution": "<fixed | declined | open>", "reason": "<text>"}]},
  "approvals": {"next_step_level": "<Level 0 | Level 1 | Level 2>", "authorized": false},
  "assumptions": [],
  "unverified": [],
  "risks": [],
  "followups": []
}
```
