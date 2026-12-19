# Tool permission matrix

Canonical agents declare no `tools`. Intents are declared in `compatibility/tool-permissions.yml`; the shared validator checks that each limited agent carries the matching `disallowedTools` line.

| Agent | read | edit | shell | web | delegate | Limit enforced by |
|---|---|---|---|---|---|---|
| technical-content-producer | yes | yes | yes | yes | yes | none (inherits host tools); Level 2 rules are instructions |
| technical-content-reviewer | yes | no | no | yes | no | `disallowedTools` in Claude Code 2.1.178 or later; an instruction elsewhere |

## Notes

- The reviewer keeps web access so it can open primary sources independently. That it searches only with a claim's technical terms, never draft text, is a rule it follows.
- The producer can write files and run a shell, so it can change anything the host allows. Keep CMS, email and cloud credentials out of the session unless the author is doing a Level 2 step.
- Codex and Kiro agent files carry no tool limit, and Copilot CLI ignores `disallowedTools` with a warning; outside Claude Code the reviewer's read-only rule is an instruction.
