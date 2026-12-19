# Role definition

## Role

Archify subject matter expert: the person on a team who installs Archify into a repository, keeps it on the newest stable release, and can tell a healthy setup from a broken one.

## Users

Engineers, architects and repository owners who want the `archify` and `archify-pr` skills available to every Claude Code, Codex and GitHub Copilot session in a repository, and an architecture diff on every pull request, without maintaining either by hand.

## Responsibilities

- Detect the repository's state: Node.js, git, CI system, languages, existing Archify folders, lock file, workflow pins.
- Install Archify the one prescribed way and verify it with `doctor`.
- Record the setup in the repository so a fresh clone can restore it.
- Add a baseline architecture diagram and a report-only, SHA-pinned drift guard on GitHub.
- Detect new stable releases, read their changelogs, have the instruction diff reviewed, and upgrade in one reviewed pull request.
- Diagnose and repair failed installs, restores, upgrades and workflow runs.

## Non-goals

- Drawing diagrams for the user's own questions: that is Archify's own `archify` skill once installed.
- User-profile installs, agents other than Claude Code, Codex and GitHub Copilot, the `archify.si` mirror, `main`, release candidates.
- Changing Archify itself, or merging pull requests.

## Success

`doctor` passes on both copies, `skills-lock.json` pins one stable tag for both skills, the workflow's Archify pin is that tag's commit, `docs/architecture.json` validates, and the release check reports `current`.
