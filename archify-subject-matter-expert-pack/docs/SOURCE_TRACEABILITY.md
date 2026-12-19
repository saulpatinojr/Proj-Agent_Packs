# Source traceability

| Fact in the pack | Source | How it was checked |
|---|---|---|
| Archify ships two skills, `archify` and `archify-pr`; `archify-pr` needs `archify` | `llms.txt` and `--list` output at v3.4.0 | `npx skills add tt-a1i/archify --list --full-depth` listed exactly those two |
| Install from a tag with `https://github.com/tt-a1i/archify/tree/<tag>` records `ref` and `commit` in `skills-lock.json` | skills CLI 1.11.0 behaviour | Installed v3.4.0 in a scratch repository and read the lock file |
| Claude Code copy in `.claude/skills/`, Codex and Copilot copy in `.agents/skills/` | skills CLI output | Same scratch install |
| `--gitignore` writes a managed block for the four folders | skills CLI 1.11.0 | Same scratch install |
| `skills install --frozen-lockfile` restores; it rejects `--yes` | skills CLI 1.11.0 | Ran both forms |
| Re-running `add` with a newer tag overwrites both copies and updates the lock | skills CLI 1.11.0 | Upgraded v3.3.5 to v3.4.0 in a scratch repository |
| `doctor` ends with `Archify is ready.` and exit 0; Node 18 or later | `archify/bin/archify.mjs` at v3.4.0 | Ran on both copies |
| `validate architecture <file> --json` prints `"ok": true` | Archify CLI help and run | Ran on Archify's own example |
| The action needs Node 20 or 22 and `fetch-depth: 0`; `drift-status` is clean, drift, skipped or error | `integrations/github-action/README.md` and `action.yml` at v3.4.0 | Ran `run.mjs` from v3.4.0 against a two-commit scratch repository: `drift-status=drift`, delta HTML and SVGs written |
| `archify.si` may be unreachable; GitHub is the documented fallback | `llms.txt` at v3.4.0 | The mirror was refused from the authoring sandbox; GitHub worked |

Archify is Apache-2.0. The pack quotes no Archify text beyond command lines and short identifiers.
