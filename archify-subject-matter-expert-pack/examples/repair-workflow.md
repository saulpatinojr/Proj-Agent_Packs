# Example: repairing a partial setup

1. A teammate restored only Claude Code's copy; `archify_release_check.py` reports `inconsistent`: an installed folder does not match the lock file.
2. The agent runs doctor (Claude copy passes, the Codex and Copilot folder is missing) and names the layer: installed folders.
3. It reruns the install command with the tag already in `skills-lock.json`, which rewrites all four folders without changing the lock.
4. Doctor passes on both copies, the release check reports `current`, and the report shows the checks before and after.
