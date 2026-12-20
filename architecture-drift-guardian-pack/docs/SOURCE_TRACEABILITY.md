# Source traceability

Credit: the upstream project is [Archify](https://github.com/tt-a1i/archify) by tt-a1i (Apache-2.0), official site https://archify.si.

| Fact in the pack | Source | How it was checked |
|---|---|---|
| The diagram toolkit ships two skills, a core skill and a pull request skill that needs it | `llms.txt` and `--list` output at v3.4.0 | `npx skills add tt-a1i/archify --list --full-depth` listed exactly those two |
| Install from a tag with `https://github.com/tt-a1i/archify/tree/<tag>` records `ref` and `commit` in `skills-lock.json` | skills CLI 1.11.0 behaviour | Installed v3.4.0 in a scratch repository and read the lock file |
| Claude Code copy in `.claude/skills/`, Codex and Copilot copy in `.agents/skills/` | skills CLI output | Same scratch install |
| `--gitignore` writes a managed block for the four folders | skills CLI 1.11.0 | Same scratch install |
| `skills install --frozen-lockfile` restores; it rejects `--yes` | skills CLI 1.11.0 | Ran both forms |
| The stable-channel manifest names the promoted release, with severity and summary | `docs/skill-updates/<skill>/stable.json` on the upstream default branch | Read it over HTTPS from GitHub on 2026-12-20: version 3.4.0, ref v3.4.0, severity normal |
| `skills update` never moves a tag-pinned install | skills CLI 1.11.0 behaviour | Pinned v3.3.5 while v3.4.0 was stable; `update -p -y` reported all skills up to date and left the lock at v3.3.5 |
| `--list --full-depth` on the tag URL lists exactly the two skills | skills CLI 1.11.0 | Ran it against v3.4.0 |
| Re-running `add` with a newer tag overwrites both copies and updates the lock | skills CLI 1.11.0 | Upgraded v3.3.5 to v3.4.0 in a scratch repository |
| `doctor` reports ready on its last line and exits 0; Node 18 or later | The core skill's CLI at v3.4.0 | Ran on both copies |
| `validate architecture <file> --json` prints `"ok": true` | The diagram toolkit CLI help and run | Ran on the diagram toolkit's own example |
| The action needs Node 20 or 22 and `fetch-depth: 0`; `drift-status` is clean, drift, skipped or error | `integrations/github-action/README.md` and `action.yml` at v3.4.0 | Ran `run.mjs` from v3.4.0 against a two-commit scratch repository: `drift-status=drift`, delta HTML and SVGs written |
| The official site's install commands, CI guide and full reference match the pack | Official site pages | Read through a web crawler on 2026-12-20: start page, CI drift guide, full reference, home page |
| The offline dry run `run.mjs --dry-run --base-diagram ... --head-diagram ...` works without git refs | Official CI guide | Ran it from v3.4.0 against the same file twice |
| The upstream mirror site may be unreachable; GitHub is the documented fallback | `llms.txt` at v3.4.0 | The mirror was refused from the authoring sandbox; GitHub worked |

The diagram toolkit is Apache-2.0. The pack quotes no the diagram toolkit text beyond command lines and short identifiers.
