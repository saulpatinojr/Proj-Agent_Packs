# Upstream coverage

What the upstream toolkit, [Archify](https://github.com/tt-a1i/archify) by tt-a1i (Apache-2.0), ships (v3.4.0 and `main` at `fdca69d`, read 2026-12-20, plus the official site's start page, CI guide and full reference) and what this pack does with each piece. "Uses" means a skill calls it; "leaves to the core skill" means the installed upstream skill already does it and this pack must not repeat it; "out of scope" is a deliberate exclusion recorded in `DESIGN_DECISIONS.md`.

## The upstream skills

| Upstream piece | This pack |
|---|---|
| Core skill: ten diagram types, one-page explainers, Code Analysis (Diagnosis), Story decks and video, `.excalidraw` and `.pptx` export, presets, locales, Offline Direct Edit | Leaves to the core skill. The pack installs, pins, verifies and upgrades it, and asks it for the one baseline `docs/architecture.json`; it never authors diagrams itself. |
| Pull request skill: diagrams for material PR or MR changes, `pr preflight`, `pr build`, `pr attach`, GitLab MR walkthroughs | Leaves to the pull request skill. Installed together with the core skill, always. |
| Explainer mode and PR offer mode lines (`on-demand`, `proactive`, `always-on`) in an agent's global rules file | Left at the upstream defaults. The lines live in a user's global rules file, outside the repository the pack manages; the agent adds one only when the user asks. |
| Maintainer skills in the upstream repository (`.agents/skills/`: review, tuning, test-value, simplify-codebase) | Not installed. They are marked internal upstream and excluded from the skills CLI listing; they are for the upstream project's own contributors. |

## Install and update

| Upstream piece | This pack |
|---|---|
| Install brief (`llms.txt`): list the package, stop unless exactly two skills, inspect destinations for unmanaged files, install both skills with `--copy`, verify with `doctor` | Uses every step: installation steps 1 (conflicts), 3 (`--list`), 4 (install), 6 (`doctor`). Replaces the brief's scope question with the one prescribed scope. |
| Mirror source and GitHub fallback | Uses the GitHub tag URL only (the brief's documented fallback), so the lock file records the tag and commit. |
| `--global`, other agents (Cursor, OpenCode, Devin), Claude.ai zip upload, Project Knowledge, Hermes and DeepSeek Harness plugins | Out of scope. |
| Stable-channel manifest (`docs/skill-updates/<skill>/stable.json`: version, tag, tree SHA, artifact SHA-256, summary, severity) | Uses it as the source of the release to install and upgrade to, confirmed on GitHub; carries its severity and summary into reports. Tree and artifact hashes are not checked (the skills CLI install does not use the zip artifact). |
| Built-in update check, in-diagram notice and their environment switches | Left at defaults. The notice reads the manifest from the mirror site; the pack's own release check reads it from GitHub. |
| Release notifications (Watch → Releases, the release Atom feed) | Not used; the release check runs on demand or on a schedule the host provides. |
| `skills update` | Not used: it never moves a tag-pinned install (verified). Upgrades rerun the install at the new tag. |

## CLI and CI

| Upstream piece | This pack |
|---|---|
| `doctor` | Uses it after every install, restore, upgrade and repair, on both copies. |
| `validate architecture` | Uses it for `docs/architecture.json` at setup and after every upgrade. |
| `render`, `deliver`, `finalize`, `check`, `browser-check`, `visual-check`, `preview`, `export-svg`, `export-excalidraw`, `inspect`, `draft`, `build`, `story *`, `migrate`, `guide`, `brands`, `examples`, `demo` | Leaves to the core skill, which drives them when it makes diagrams. |
| `code-analysis check`, `drift`, `task` and the rest | Leaves to the core skill locally; in CI the action runs Code Analysis for TS/JS, Python, Java and Kotlin. |
| GitHub Action: diagram compare, Code Analysis drift, sticky comment, `fail-on-drift`, artifacts, `preview-base-url` | Uses compare plus Code Analysis in one report-only job, SHA-pinned. `fail-on-drift` stays off and `preview-base-url` unset until the owner decides. |
| Action recipe that commits refreshed README SVGs on merge (`contents: write`) | Out of scope: it needs write access to the default branch. |

## Overlap with packs in this repository

| Pack or skill | Relationship |
|---|---|
| The five Draw.io skills in the six cloud packs (`drawio-*`, `diagram-validation-and-evidence`) | Different tool and format (draw.io XML). No duplication; a repository can carry both. |
| `github-expert-engineer-pack` `github-actions-workflows-and-security` | General Actions hardening, including pinning to commit SHAs. This pack writes and re-pins one specific workflow; it does not restate the general guidance. |
| `cloud-documentation-archivist-pack` `explanation-and-architecture-docs` | Writes architecture documentation in prose. Complementary: the diagram is the toolkit's job, the narrative is the archivist's. |
| `hypervelocity-engineer-pack` agentic workflow skills | Unrelated (GitHub Agentic Workflows). |

No other pack installs or configures third-party agent skills with the skills CLI.
