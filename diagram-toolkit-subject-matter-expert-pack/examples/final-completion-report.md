# Example completion report

```json
{
  "status": "COMPLETE_VERIFIED",
  "outcome": "the diagram toolkit v3.4.0 installed for Claude Code, Codex and GitHub Copilot on branch chore/diagram-toolkit-v3.4.0.",
  "acceptance_criteria": [
    {"id": "doctor-both-copies", "status": "passed", "evidence": "Both doctor runs ended with a ready report"}
  ],
  "toolkit_release": {"before_tag": null, "after_tag": "v3.4.0", "after_commit": "50e924bcff4a9c89feb831b3ba94539e9cd84f72", "latest_tag": "v3.4.0"},
  "repository_changes": [{"action": "installed", "path": "skills-lock.json", "reason": "Pins both skills to v3.4.0"}],
  "checks": [{"check": "doctor .claude/skills/archify", "method": "command", "status": "passed", "evidence": "doctor reported ready", "exit_code": 0}],
  "breaking_changes": [],
  "independent_review": "Not run: first install.",
  "unverified": [],
  "remaining_risks": [],
  "rollback": "Remove both skills with the skills CLI and revert the commit.",
  "followups": ["Push and open the pull request once approved."]
}
```
