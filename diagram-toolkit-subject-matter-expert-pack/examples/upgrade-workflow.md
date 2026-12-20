# Example: upgrading to a new stable release

1. `toolkit_release_check.py` reports `update_available` from v3.3.5 to v3.4.0.
2. The agent clones v3.4.0 into a temporary folder, reads the 3.4.0 changelog (new the upstream diff action, Offline Direct Edit, workflow label clearance now enforced at the standard quality level), and fetches v3.3.5 for the diff.
3. diagram-toolkit-upgrade-reviewer reads the skill and CLI diff and recommends "proceed with changes": note the label clearance rule for workflow diagrams.
4. On `chore/diagram-toolkit-v3.4.0` the agent reruns the install command with the new tag, runs doctor on both copies, rewrites the workflow pins, validates `docs/architecture.json`, and updates the tag in `AGENTS.md` and `CLAUDE.md`.
5. The release check now reports `current`. The pull request body lists the changelog highlights, the reviewer's note and the rollback.
