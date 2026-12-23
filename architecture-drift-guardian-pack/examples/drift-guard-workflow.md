# Example: adding the drift guard

1. With the diagram toolkit installed, the agent asks the core skill for a source-backed runtime architecture diagram saved at `docs/architecture.json`, reviews each component against the code, and runs `validate architecture docs/architecture.json --json` until it prints `"ok": true`.
2. `write_drift_guard.py --repo . --toolkit-tag v3.4.0 --language ts --source-root src` writes the workflow with checkout, setup-node, the toolkit's diff action and upload-artifact pinned to full SHAs, and adds `/.diagram-diff/` to `.gitignore`.
3. `--check` shows four pins and no unpinned lines; the toolkit SHA equals the lock file's commit.
4. After the user approves the push, the pull request's run posts the sticky comment with `drift-status: clean`. Until then the report says PREPARED_NOT_VERIFIED.
