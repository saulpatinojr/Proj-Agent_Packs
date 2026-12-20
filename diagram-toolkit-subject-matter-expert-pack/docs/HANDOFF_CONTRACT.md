# Handoff contract

The primary sends `diagram-toolkit-upgrade-reviewer` the goal, the repository, the installed tag and commit (or none), the candidate tag and commit, the changelog entries in between, the diff of both skills' `SKILL.md` files and the core skill's `references/` and `bin/` folders, the specific questions, and the prohibited actions.

The reviewer returns located findings (severity, location, evidence, impact, recommended change, blocking), the items it checked, what it could not see, and a recommendation: proceed, proceed with changes, or stop. It inherits no private context and changes nothing.

The primary reconciles, decides within its approval level, and owns completion. Without delegation, the primary runs the same review and reports it as not independent. The template is `templates/handoff.md`.
