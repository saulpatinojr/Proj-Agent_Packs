# Example: first install on a GitHub repository

Request: "Install the diagram toolkit in this repo."

1. `toolkit_state.py --repo . --latest` reports Node v22, a clean tree on `main`, `install_state: not_installed`, `latest.tag: v3.4.0`, `action_language: ts`, `source_root: src`.
2. The agent creates `chore/diagram-toolkit-v3.4.0`, says the install downloads third-party skills that run with agent permissions, and runs the pinned install for claude-code, codex and github-copilot.
3. Doctor on `.claude/skills/archify` and `.agents/skills/archify` both report ready; the state report shows `installed`, both lock entries at `v3.4.0` and commit `50e924b...`, and the `.gitignore` block.
4. It writes the `<!-- diagram-toolkit:start -->` section into `AGENTS.md` and `CLAUDE.md` and commits four files.
5. It reports COMPLETE_VERIFIED for the local install and asks whether to push and open the pull request, then offers the drift guard.
