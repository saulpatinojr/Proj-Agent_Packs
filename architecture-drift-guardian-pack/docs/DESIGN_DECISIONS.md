# Design decisions

1. **One prescribed path.** The owner prefers a single implementation path with no optionality, so every skill fixes its choices (source, scope, agents, mode, lock, CI shape) and repairs toward them instead of offering alternatives.
2. **GitHub tag URL, not the upstream mirror site.** The tag URL pins the exact release, records `ref` and `commit` in `skills-lock.json`, and works where the mirror is blocked. `main` runs ahead of releases, so it is never used.
3. **Project scope for three agents.** The repository owns the version. Claude Code, Codex and GitHub Copilot match the owner's agent framework; Codex and Copilot share `.agents/skills/`.
4. **Commit the lock, ignore the folders.** Each copy is about 29 MB and an upgrade rewrites hundreds of files. Committing only `skills-lock.json` keeps upgrade pull requests reviewable; `skills install --frozen-lockfile` restores the exact content, and the `AGENTS.md` / `CLAUDE.md` section tells every agent how.
5. **Report-only drift guard.** The workflow comments and never blocks until the owner decides. Every action, including the diagram toolkit's, is pinned to a full commit SHA; the toolkit pin is the installed release's tag commit, so skills and CI move together.
6. **Code Analysis only where the action supports it.** The action's adapters are ts, py, java and kotlin; other repositories get the diagram comparison only.
7. **A reviewer for upgrades.** the diagram toolkit's skills are instructions that run with agent permissions, so each upgrade's instruction diff gets an independent, read-only review.
8. **Scripts read, agents act.** The three scripts never install or push; they report state as JSON so the agent's decisions rest on evidence.
9. **Hand-authored on the pack standard.** Written to the layout of the existing packs and checked with the shared validator, without the paid generation pipeline.
10. **The maintainers' stable channel decides the release.** The upstream stable-channel manifest names the release the maintainers promote; a tag can exist before it is promoted. The scripts read the manifest, confirm the tag on GitHub, and fall back to the newest stable tag only when the manifest is unreadable, saying so.
11. **Leave the upstream skills' own features to them.** Diagram authoring, explainers, Code Analysis, Story, exports and pull request walkthroughs belong to the installed upstream skills. This pack only installs, pins, verifies, upgrades and repairs them, and asks the core skill for one baseline diagram. `docs/UPSTREAM_COVERAGE.md` maps every upstream piece.
12. **Reinstall to upgrade, not `skills update`.** `skills update` treats a tag-pinned install as current and never moves it, so upgrades rerun the install with the new tag.
