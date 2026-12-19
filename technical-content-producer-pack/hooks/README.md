# Content hooks and helpers

Nothing in this folder is installed as a native hook. APM copies hook commands verbatim and does not deploy the scripts they call, so any command path would break after install. These are portable helpers you run by hand, or that an installer can wire to its own pack home.

| Helper | Purpose and activation | Inputs and dependencies | Behaviour and output | Failure handling and guardrails |
|---|---|---|---|---|
| `pre-content-session.sh` and `.ps1` | At the start of content work, show which working files the workspace has | Content workspace folder (default current folder); Python 3.11 or later | Runs `tooling/content_lint.py preflight`: reports whether `.content-studio/` exists, which of the voice profile, publication profile and workboard are present, and how many ledgers and reviews exist | Read-only; prints names and counts only, never file contents |
| `post-content-draft.sh` and `.ps1` | Before review or handoff, lint a draft | Draft path, content workspace, optional completion report JSON | Runs `content_lint.py lint`: front matter and title, placeholders, the publication profile's banned phrases, long-dash rule, minimum words and headings and closing section, the claim ledger's presence, and a short list of machine-writing tells as warnings. With a report path, also runs the completion contract check | Exit 0 when the lint passes, 1 when it finds errors; read-only; never runs commands named in a draft or report |

The lint is a local aid, not proof. It checks wording and shape against the profile, not whether the claims are true; that is the reviewer's job. The completion report it checks is a local evidence index, not a record that anything was published.

Native hook samples for Claude Code, Copilot, Codex, Kiro and Gemini CLI are not provided, because their payload and output formats differ and were not exercised for this pack.
