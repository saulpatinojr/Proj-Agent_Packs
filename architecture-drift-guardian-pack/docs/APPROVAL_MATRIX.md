# Approval matrix

| Action | Level | Notes |
|---|---|---|
| Read the repository, run the state and release scripts, doctor, validate, `git ls-remote`, clone the diagram toolkit into a temporary folder | Level 0 | No repository change |
| Create a `chore/diagram-toolkit-<tag>` branch in the repository the user named | Level 1 | Part of the requested task |
| Run the prescribed install, restore or upgrade | Level 1 | Downloads third-party skills that run with agent permissions; the agent says so first |
| Write `docs/architecture.json`, the workflow, `.gitignore` lines and the `AGENTS.md` / `CLAUDE.md` section; commit on the branch | Level 1 | Local and reviewable |
| Push a branch, open or update a pull request | Level 2 | Unless the user asked for a pull request |
| Merge, change the default branch, change branch protection | Level 2 | Merging is always the owner's |
| Install into a repository the user did not name | Level 2 | |
| Resolve an unmanaged the diagram toolkit folder conflict, delete files the pack did not create | Level 2 | Never done silently |
| `fail-on-drift: 'true'`, `contents: write` | Level 2 | The owner's decision |
| Install a release the reviewer stopped | Level 2 | |
| `--global`, `--force`, `--bypass-audit`, another source | Level 2 | Outside the prescribed setup |
