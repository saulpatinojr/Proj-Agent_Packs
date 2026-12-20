# Tool permission matrix

| Agent | Read | Edit | Shell | Web | Delegate | MCP |
|---|---|---|---|---|---|---|
| diagram-toolkit-subject-matter-expert | yes | yes | yes | yes | yes | host default |
| diagram-toolkit-upgrade-reviewer | yes | no (enforced in Claude Code) | yes, read-only by rule | yes | no (enforced in Claude Code) | no (enforced in Claude Code) |

The reviewer's `disallowedTools` line matches `compatibility/tool-permissions.yml`. A shell can still write, so the reviewer's limit on commands is behavioural; its body says so. In clients other than Claude Code the reviewer's limits are behavioural unless the installer or host restricts its tools.
