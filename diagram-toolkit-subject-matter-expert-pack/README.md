# Diagram Toolkit Subject Matter Expert agent pack

Version 1.0.0. Built to agent-pack-prompt v2.3. One user-facing primary agent, one optional read-only specialist, four skills, one instruction file and five prompts for installing, verifying, upgrading and repairing the diagram toolkit in any repository.

## Credit

This pack installs and maintains [Archify](https://github.com/tt-a1i/archify), an open-source agent skill by tt-a1i (Apache-2.0, official site https://archify.si). Every diagram, explainer, Code Analysis run and pull request walkthrough is Archify's work; this pack only installs, pins, verifies, upgrades and repairs it, and ships none of its code.

## What is in the pack

- `apm.yml` and `.apm/`: the canonical source, with `agents/`, `skills/`, `instructions/` and `prompts/`. Every vendor file is generated from here. Each skill folder carries its own scripts, so a skill works when installed alone.
- `docs/`: role definition, approval, handoff and permission contracts, inventories, design decisions, source traceability and maintenance notes.
- `compatibility/`: capability map, compatibility matrix, optional skills, vendor sources, and `tool-permissions.yml` (each agent's intended permissions).
- `hooks/`: a manual completion report check. Nothing here is installed as a native hook.
- `examples/`: worked install, drift guard, upgrade and repair workflows, and a completion report.
- `templates/`: reviewer handoff and completion report.
- `tests/`: report contract, capability coverage, trigger cases, generated skill coverage, fixtures and offline unit tests for the three skill scripts.
- `tooling/`: `completion_contract.py`, the completion report check.

## The prescribed setup

| Piece | Value |
|---|---|
| Install | `npx -y skills@latest add https://github.com/tt-a1i/archify/tree/<tag> --skill archify --skill archify-pr --agent claude-code --agent codex --agent github-copilot --copy --yes --gitignore --no-telemetry` |
| Release | Newest stable `vX.Y.Z` tag, resolved with `git ls-remote` |
| Committed | `skills-lock.json`, the `.gitignore` block, an `<!-- diagram-toolkit:start -->` section in `AGENTS.md` and `CLAUDE.md` |
| Not committed | `.claude/skills/archify*` and `.agents/skills/archify*` (restored with `npx -y skills@latest install --frozen-lockfile --no-telemetry`) |
| Verified by | `node .claude/skills/archify/bin/archify.mjs doctor` and the same for `.agents/skills/archify` |
| CI (GitHub) | `.github/workflows/architecture-diff.yml`, report only, every action SHA-pinned, Code Analysis for TS/JS, Python, Java or Kotlin |

## Before you use it

The repositories it works on need Node.js 18 or later (22 recommended), `npx`, and network access to github.com and the npm registry. The drift guard needs a GitHub repository with Actions enabled.

## Install

Into a project with APM, for the clients that project uses:

```bash
apm install saulpatinojr/Proj-Agent_Packs/diagram-toolkit-subject-matter-expert-pack --target claude,copilot,codex
```

Into the user profile, so the agent can install the diagram toolkit in every repository: use the Code Workflow installer.

## Use

Invoke `diagram-toolkit-subject-matter-expert` from the client's agent picker, or use a prompt: install-diagram-toolkit, add-diagram-drift-guard, check-diagram-toolkit-health, upgrade-diagram-toolkit, troubleshoot-diagram-toolkit. The `diagram-toolkit-upgrade-reviewer` specialist is not user-invocable; the primary delegates to it before upgrades.

## Permissions

Canonical agents declare no `tools`. See `docs/TOOL_PERMISSION_MATRIX.md` and `compatibility/tool-permissions.yml`. In Claude Code the reviewer is denied editing, delegation and MCP tools; it keeps a shell for `git diff` and read-only toolkit commands, and its body says that a shell can change things, so that limit is a rule it follows. The primary gets the host's tools. The approval levels are in `docs/APPROVAL_MATRIX.md` and, for the model, in the always-on contract instruction.

## Check the scripts and reports by hand

```bash
python .apm/skills/diagram-toolkit-installation/scripts/toolkit_state.py --repo /path/to/repo --latest
python .apm/skills/diagram-toolkit-release-maintenance/scripts/toolkit_release_check.py --repo /path/to/repo
python tooling/completion_contract.py report.json
python -m unittest discover -s tests
```

## Build and validate

```bash
python ../tooling/validate_pack.py . --install-check   # shared validator; writes the validation report
python ../tooling/build_pack.py .                      # shared builder; writes the archives and artifact catalog
```
