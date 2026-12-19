# Handoff contract

The primary sends `archify-upgrade-reviewer` the goal, the repository, the installed tag and commit (or none), the candidate tag and commit, the changelog entries in between, the diff of `archify/SKILL.md`, `archify-pr/SKILL.md`, `archify/references/` and `archify/bin/`, the specific questions, and the prohibited actions.

The reviewer returns located findings (severity, location, evidence, impact, recommended change, blocking), the items it checked, what it could not see, and a recommendation: proceed, proceed with changes, or stop. It inherits no private context and changes nothing.

The primary reconciles, decides within its approval level, and owns completion. Without delegation, the primary runs the same review and reports it as not independent. The template is `templates/handoff.md`.
