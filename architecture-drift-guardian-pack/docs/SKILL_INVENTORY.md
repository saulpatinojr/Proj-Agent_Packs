# Skill inventory

| Skill | Script | Use |
|---|---|---|
| diagram-toolkit-installation | `scripts/toolkit_state.py` | Inspect a repository, install or restore the diagram toolkit the prescribed way, verify with doctor, record the setup. |
| diagram-toolkit-ci-drift-guard | `scripts/write_drift_guard.py`, `scripts/architecture-diff.workflow.yml` | Baseline `docs/architecture.json` and a report-only, SHA-pinned architecture diff workflow on GitHub. |
| diagram-toolkit-release-maintenance | `scripts/toolkit_release_check.py` | Detect a newer stable release, review it, upgrade in one step, move the pins, revalidate. |
| diagram-toolkit-troubleshooting | none | Layered diagnosis and fixes that return the repository to the prescribed setup. |

Each script uses only the Python 3.10+ standard library and `git`; none needs a GitHub token.
