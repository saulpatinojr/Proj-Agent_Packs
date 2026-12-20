# Diagram toolkit subject matter expert hooks

Nothing in this folder is installed as a native hook. APM copies hook commands verbatim and does not deploy the scripts they call, so a pack-relative command would break after install. The helper below runs by hand or from CI.

| Helper | Purpose and activation | Inputs and dependencies | Behaviour and output | Failure handling and guardrails |
|---|---|---|---|---|
| `post-toolkit-work.sh` / `.ps1` (manual) | Check a completion report against the pack's report contract | A completion report JSON file; Python 3.10+ | Runs `tooling/completion_contract.py`; prints `valid` and error names; exit 0 valid, 1 invalid, 2 unreadable | Checks structure and consistency only; a valid report is not proof that the work happened |

The skills' own scripts (`toolkit_state.py`, `write_drift_guard.py --check`, `toolkit_release_check.py`) are read-only and can also run in CI, for example a weekly job that runs the release check and reports when the status is not `current`.
