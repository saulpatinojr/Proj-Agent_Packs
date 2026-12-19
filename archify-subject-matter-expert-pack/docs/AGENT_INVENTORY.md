# Agent inventory

| Agent | User-invocable | Intent | Purpose |
|---|---|---|---|
| archify-subject-matter-expert | yes | delegate, edit, read, shell, web | Installs, verifies, upgrades and repairs Archify in a repository; owns completion. |
| archify-upgrade-reviewer | no | read, shell, web | Read-only review of a release's changelog and instruction diff before it is installed; returns findings and a recommendation. |

The reviewer exists because Archify's skills are third-party instructions that run with the loading agent's permissions. An independent read before each upgrade is the one review this role always needs.
