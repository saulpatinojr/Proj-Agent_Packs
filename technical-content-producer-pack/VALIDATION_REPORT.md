# VALIDATION_REPORT

Pack: technical-content-producer 1.0.0
Standard: agent-pack-prompt v2.3
Validated: 2026-12-20
Status: PASS

Checks: 175  Passed: 175  Failed: 0  Skipped: 0

## Scope

2 agents, 13 skills, 2 instruction files, 12 prompts; targets copilot, claude, codex, kiro, gemini, agent-skills.

## Failed checks

- None

## Not established

- Agents appear and run in the VS Code agent pane for Claude Code, Codex, and GitHub Copilot.
- A user-profile install (Code Workflow installer, or `apm install -g`) behaves identically on Windows and macOS.
- Kiro and Antigravity IDE behaviour, and Gemini CLI behaviour, on a live install.
- Model behaviour of the agents when actually invoked; tests cover helper code and contracts only.
- Hook behaviour: hooks ship as helper scripts and samples; no native hook was installed or exercised.
- Tool limits outside Claude Code (2.1.178 or later): Codex and Kiro agent files carry none, and Copilot CLI 1.0.121 ignored disallowedTools with a warning (one run, 2026-12-08); Copilot in VS Code and on GitHub was not tried.
- Search on macOS, Linux and WSL: a limited agent without a shell gets no Glob or Grep there (documented, not run).

## Check inventory

| Kind | Check | Result | Detail |
|---|---|---|---|
| structural | required artifact apm.yml | pass |  |
| structural | required artifact DESCRIPTION.md | pass |  |
| structural | required artifact README.md | pass |  |
| structural | required artifact LICENSE | pass |  |
| structural | required artifact PORTABLE_AGENT_SKILL_PACK_AUTHORING_PROMPT.md | pass |  |
| structural | required artifact docs (contains at least one file) | pass |  |
| structural | required artifact compatibility (contains at least one file) | pass |  |
| structural | required artifact examples (contains at least one file) | pass |  |
| structural | required artifact templates (contains at least one file) | pass |  |
| structural | required artifact hooks/README.md | pass |  |
| structural | required artifact tests (contains at least one file) | pass |  |
| structural | required artifact .apm/agents (contains at least one file) | pass |  |
| structural | required artifact .apm/skills (contains at least one file) | pass |  |
| structural | required artifact .apm/instructions (contains at least one file) | pass |  |
| structural | required artifact .apm/prompts (contains at least one file) | pass |  |
| structural | no stale folder targets/ | pass |  |
| structural | no stale folder claude-code/ | pass |  |
| structural | no stale folder gemini-cli/ | pass |  |
| structural | no stale folder github-copilot/ | pass |  |
| structural | no stale folder openai-codex/ | pass |  |
| structural | no stale folder instructions/ | pass |  |
| structural | no stale folder prompts/ | pass |  |
| structural | no __pycache__ or .pyc outside tests/ and tooling/ | pass |  |
| structural | no archives at pack root | pass |  |
| structural | no native hook JSON for APM to deploy | pass | native hooks would carry repository-relative commands; hooks ship as helper scripts and samples |
| structural | no per-pack copy of tooling/validate_pack.py (shared tooling lives at the repository root) | pass |  |
| structural | no per-pack copy of tooling/build_pack.py (shared tooling lives at the repository root) | pass |  |
| structural | apm.yml uses only APM-defined fields | pass |  |
| structural | apm.yml has name and version | pass |  |
| structural | apm.yml version is semantic | pass |  |
| structural | apm.yml name equals the pack folder name without -pack | pass | technical-content-producer vs technical-content-producer-pack |
| structural | apm.yml targets are valid APM targets | pass | targets: ['copilot', 'claude', 'codex', 'kiro', 'gemini', 'agent-skills'] |
| structural | at least one agent | pass |  |
| structural | agent technical-content-producer: name and description present | pass |  |
| structural | agent technical-content-producer: file name equals name | pass |  |
| structural | agent technical-content-producer: no tools field (declared in compatibility/tool-permissions.yml) | pass |  |
| structural | agent technical-content-producer: every frontmatter line is a key: value pair | pass |  |
| structural | agent technical-content-producer: frontmatter is a YAML mapping | pass |  |
| structural | agent technical-content-producer: intent declared in compatibility/tool-permissions.yml | pass |  |
| structural | agent technical-content-producer: intent uses known words, with inherit only on its own | pass |  |
| structural | agent technical-content-producer: disallowedTools matches the declared intent | pass |  |
| structural | agent technical-content-producer: description within 1024 characters | pass |  |
| structural | agent technical-content-producer: body within 300 lines | pass |  |
| structural | agent technical-content-reviewer: name and description present | pass |  |
| structural | agent technical-content-reviewer: file name equals name | pass |  |
| structural | agent technical-content-reviewer: no tools field (declared in compatibility/tool-permissions.yml) | pass |  |
| structural | agent technical-content-reviewer: every frontmatter line is a key: value pair | pass |  |
| structural | agent technical-content-reviewer: frontmatter is a YAML mapping | pass |  |
| structural | agent technical-content-reviewer: intent declared in compatibility/tool-permissions.yml | pass |  |
| structural | agent technical-content-reviewer: intent uses known words, with inherit only on its own | pass |  |
| structural | agent technical-content-reviewer: disallowedTools matches the declared intent | pass |  |
| structural | agent technical-content-reviewer: read-only description and read-only intent go together | pass |  |
| structural | agent technical-content-reviewer: a limited agent sets no field that widens it | pass |  |
| structural | agent technical-content-reviewer: description within 1024 characters | pass |  |
| structural | agent technical-content-reviewer: body within 300 lines | pass |  |
| structural | exactly one user-invocable primary agent | pass | user-invocable agents: 1 |
| structural | tool-permissions.yml covers every agent | pass | missing: [] |
| structural | at least one skill | pass |  |
| structural | skill content-repurposing: SKILL.md with name equal to folder | pass |  |
| structural | skill content-repurposing: description within 1024 characters | pass |  |
| structural | skill content-strategy-and-workboard: SKILL.md with name equal to folder | pass |  |
| structural | skill content-strategy-and-workboard: description within 1024 characters | pass |  |
| structural | skill editorial-quality-gate: SKILL.md with name equal to folder | pass |  |
| structural | skill editorial-quality-gate: description within 1024 characters | pass |  |
| structural | skill editorials-and-opinion: SKILL.md with name equal to folder | pass |  |
| structural | skill editorials-and-opinion: description within 1024 characters | pass |  |
| structural | skill independent-content-review: SKILL.md with name equal to folder | pass |  |
| structural | skill independent-content-review: description within 1024 characters | pass |  |
| structural | skill newsletter-issues: SKILL.md with name equal to folder | pass |  |
| structural | skill newsletter-issues: description within 1024 characters | pass |  |
| structural | skill podcast-transcripts: SKILL.md with name equal to folder | pass |  |
| structural | skill podcast-transcripts: description within 1024 characters | pass |  |
| structural | skill product-and-service-reviews: SKILL.md with name equal to folder | pass |  |
| structural | skill product-and-service-reviews: description within 1024 characters | pass |  |
| structural | skill publication-profile-and-handoff: SKILL.md with name equal to folder | pass |  |
| structural | skill publication-profile-and-handoff: description within 1024 characters | pass |  |
| structural | skill source-verification-and-citation: SKILL.md with name equal to folder | pass |  |
| structural | skill source-verification-and-citation: description within 1024 characters | pass |  |
| structural | skill technical-blog-posts: SKILL.md with name equal to folder | pass |  |
| structural | skill technical-blog-posts: description within 1024 characters | pass |  |
| structural | skill visual-and-teaching-elements: SKILL.md with name equal to folder | pass |  |
| structural | skill visual-and-teaching-elements: description within 1024 characters | pass |  |
| structural | skill voice-and-author-profile: SKILL.md with name equal to folder | pass |  |
| structural | skill voice-and-author-profile: description within 1024 characters | pass |  |
| structural | instruction content-workspace-files.instructions.md: description and applyTo | pass |  |
| structural | instruction technical-content-producer-contract.instructions.md: description and applyTo | pass |  |
| structural | prompt assemble-newsletter.prompt.md: description | pass |  |
| structural | prompt capture-voice-profile.prompt.md: description | pass |  |
| structural | prompt clean-podcast-transcript.prompt.md: description | pass |  |
| structural | prompt draft-blog-post.prompt.md: description | pass |  |
| structural | prompt plan-content-calendar.prompt.md: description | pass |  |
| structural | prompt prepare-for-publication.prompt.md: description | pass |  |
| structural | prompt repurpose-content.prompt.md: description | pass |  |
| structural | prompt review-draft.prompt.md: description | pass |  |
| structural | prompt verify-claims.prompt.md: description | pass |  |
| structural | prompt write-editorial.prompt.md: description | pass |  |
| structural | prompt write-podcast-episode.prompt.md: description | pass |  |
| structural | prompt write-product-review.prompt.md: description | pass |  |
| structural | authoring prompt is version 2.2 or later | pass |  |
| structural | installed content .apm/agents/technical-content-producer.agent.md: references only installed things | pass |  |
| structural | installed content .apm/agents/technical-content-reviewer.agent.md: references only installed things | pass |  |
| structural | installed content .apm/instructions/content-workspace-files.instructions.md: references only installed things | pass |  |
| structural | installed content .apm/instructions/technical-content-producer-contract.instructions.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/assemble-newsletter.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/capture-voice-profile.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/clean-podcast-transcript.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/draft-blog-post.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/plan-content-calendar.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/prepare-for-publication.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/repurpose-content.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/review-draft.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/verify-claims.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/write-editorial.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/write-podcast-episode.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/prompts/write-product-review.prompt.md: references only installed things | pass |  |
| structural | installed content .apm/skills/content-repurposing/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/content-strategy-and-workboard/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/content-strategy-and-workboard/workboard-template.md: references only installed things | pass |  |
| structural | installed content .apm/skills/editorial-quality-gate/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/editorial-quality-gate/ai-tell-catalog.md: references only installed things | pass |  |
| structural | installed content .apm/skills/editorials-and-opinion/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/independent-content-review/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/independent-content-review/review-rubric.md: references only installed things | pass |  |
| structural | installed content .apm/skills/newsletter-issues/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/podcast-transcripts/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/product-and-service-reviews/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/publication-profile-and-handoff/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/publication-profile-and-handoff/publication-profile-template.md: references only installed things | pass |  |
| structural | installed content .apm/skills/source-verification-and-citation/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/source-verification-and-citation/claim-ledger-template.md: references only installed things | pass |  |
| structural | installed content .apm/skills/technical-blog-posts/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/technical-blog-posts/layout-catalog.md: references only installed things | pass |  |
| structural | installed content .apm/skills/visual-and-teaching-elements/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/voice-and-author-profile/SKILL.md: references only installed things | pass |  |
| structural | installed content .apm/skills/voice-and-author-profile/voice-profile-template.md: references only installed things | pass |  |
| structural | pack doc README.md: describes the current layout | pass |  |
| structural | pack doc DESCRIPTION.md: describes the current layout | pass |  |
| structural | pack doc hooks/README.md: describes the current layout | pass |  |
| structural | pack doc docs/AGENT_INVENTORY.md: describes the current layout | pass |  |
| structural | pack doc docs/APPROVAL_MATRIX.md: describes the current layout | pass |  |
| structural | pack doc docs/EVALUATION_PLAN.md: describes the current layout | pass |  |
| structural | pack doc docs/HANDOFF_CONTRACT.md: describes the current layout | pass |  |
| structural | pack doc docs/MAINTENANCE.md: describes the current layout | pass |  |
| structural | pack doc docs/PROMPT_INVENTORY.md: describes the current layout | pass |  |
| structural | pack doc docs/SECURITY_AND_DATA_HANDLING.md: describes the current layout | pass |  |
| structural | pack doc docs/SKILL_INVENTORY.md: describes the current layout | pass |  |
| structural | pack doc docs/SOURCE_TRACEABILITY.md: describes the current layout | pass |  |
| structural | pack doc docs/TOOL_PERMISSION_MATRIX.md: describes the current layout | pass |  |
| structural | pack doc compatibility/capability-map.yml: describes the current layout | pass |  |
| structural | pack doc compatibility/compatibility-matrix.yml: describes the current layout | pass |  |
| structural | pack doc compatibility/optional-skills.yml: describes the current layout | pass |  |
| structural | pack doc compatibility/tool-permissions.yml: describes the current layout | pass |  |
| structural | pack doc compatibility/vendor-sources.yml: describes the current layout | pass |  |
| structural | tests/skill-coverage.yml lists exactly the shipped skills | pass | missing: [] extra: [] |
| structural | tests/skill-coverage.yml has an activation statement for every skill | pass |  |
| structural | tests/capability-coverage.yml refers only to skills the pack ships | pass |  |
| structural | tests/capability-coverage.yml prompt files exist | pass |  |
| structural | tests/capability-coverage.yml names every skill exactly once | pass | 13 requirements for 13 skills |
| structural | tests/trigger-cases.yml refers only to skills the pack ships | pass |  |
| structural | tests/trigger-cases.yml prompt files exist | pass |  |
| structural | an always-on contract instruction exists (.apm/instructions/*contract*.instructions.md) | pass |  |
| structural | contract instruction states every short value listed in report-contract.yml | pass |  |
| structural | contract instruction states the fallback sentence | pass |  |
| structural | status names used in installed content are defined in report-contract.yml | pass |  |
| executable | pack unit tests (python -m unittest discover -s tests) | pass | OK |
| executable | apm compile --validate | pass | [*] All primitives validated successfully! |
| executable | apm install --target copilot,claude,codex,kiro,gemini,agent-skills succeeds | pass |  |
| executable | copilot: 2 agents generated | pass | found 2 |
| executable | claude: 2 agents generated | pass | found 2 |
| executable | codex: 2 agents generated | pass | found 2 |
| executable | kiro: 2 agents generated | pass | found 2 |
| executable | claude: technical-content-reviewer keeps its tool limits after install | pass |  |
| executable | no hook files generated | pass |  |
| executable | claude: instructions generated as rules | pass | found 2 |
| executable | generated vendor files reference only installed things | pass |  |
