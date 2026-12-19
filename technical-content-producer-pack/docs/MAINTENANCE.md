# Maintenance

- A released pack is frozen: any change inside this folder needs a version bump in `apm.yml` and a regenerated root manifest in the same pull request.
- After changing a skill, run `python tooling/skill_coverage.py technical-content-producer-pack` from the repository root, then the shared validator.
- Review `compatibility/vendor-sources.yml` yearly; disclosure rules for reviews change by country.
- When the author's site changes its writing guide, refresh the publication profile in the author's workspace, not in this pack. The pack ships no author-specific content.
