# archify-subject-matter-expert 1.0.0: artifact catalog

Every file in this pack, with its purpose and location. Contents are in the files themselves.

| ARTIFACT NAME | PURPOSE | LOCATION |
|---|---|---|
| archify-subject-matter-expert.agent.md | Canonical agent: Archify subject matter expert that installs Archify into any repository the one supported way, verifies it, adds a SHA-pinned architecture drift check to pull requests, keeps it on the newest stable release with reviewed upgrades, and repairs broken setups, with approval-gated pushes and pull requests. | .apm/agents/archify-subject-matter-expert.agent.md |
| archify-upgrade-reviewer.agent.md | Canonical agent: Read-only independent reviewer of an Archify release before it is installed or upgraded in a repository; reads the changelog and the diff of the skill instructions and CLI, and returns located findings and a proceed, proceed with changes or stop recommendation without editing anything. | .apm/agents/archify-upgrade-reviewer.agent.md |
| archify-subject-matter-expert-contract.instructions.md | Canonical instruction: Approval levels, specialist handoff rules and the completion report format for the Archify Subject Matter Expert pack. Always on; the pack's agents, skills and prompts refer to it. | .apm/instructions/archify-subject-matter-expert-contract.instructions.md |
| add-archify-drift-guard.prompt.md | Canonical prompt: Add a baseline architecture diagram and a SHA-pinned Archify architecture diff workflow to a GitHub repository | .apm/prompts/add-archify-drift-guard.prompt.md |
| check-archify-health.prompt.md | Canonical prompt: Check whether a repository's Archify setup is healthy and on the newest stable release, without changing anything | .apm/prompts/check-archify-health.prompt.md |
| install-archify.prompt.md | Canonical prompt: Install Archify into a repository the one supported way, verify it, and prepare the change for review | .apm/prompts/install-archify.prompt.md |
| troubleshoot-archify.prompt.md | Canonical prompt: Diagnose and repair a failed Archify install, restore, upgrade, doctor run or architecture diff workflow | .apm/prompts/troubleshoot-archify.prompt.md |
| upgrade-archify.prompt.md | Canonical prompt: Upgrade a repository's Archify to the newest stable release with a reviewed changelog and diff, as one pull request | .apm/prompts/upgrade-archify.prompt.md |
| SKILL.md | Canonical skill: Add Archify's architecture drift check to a GitHub repository - a source-backed baseline docs/architecture.json made with the installed archify skill, and an archify-action workflow pinned to full commit SHAs that compares the diagram on every pull request, adds Code Analysis for TypeScript, JavaScript, Python, Java or Kotlin sources, and posts one sticky report comment without blocking merges. Use when a user wants architecture diffs on pull requests, a CI drift guard, the archify-action, or a committed architecture diagram that stays current. | .apm/skills/archify-ci-drift-guard/SKILL.md |
| architecture-diff.workflow.yml | Canonical skill | .apm/skills/archify-ci-drift-guard/scripts/architecture-diff.workflow.yml |
| write_drift_guard.py | Canonical skill | .apm/skills/archify-ci-drift-guard/scripts/write_drift_guard.py |
| SKILL.md | Canonical skill: Install Archify (the tt-a1i/archify archify and archify-pr agent skills) into one repository the single supported way - project scope, pinned to the newest stable release tag, for Claude Code, Codex and GitHub Copilot, with skills-lock.json committed, the skill folders git-ignored, restore instructions in the repository's agent context files, and doctor verification. Use when a user asks to install, add, set up, restore or re-install Archify in a repository, or when a clone has skills-lock.json but no Archify skill folders. | .apm/skills/archify-installation/SKILL.md |
| archify_state.py | Canonical skill | .apm/skills/archify-installation/scripts/archify_state.py |
| SKILL.md | Canonical skill: Keep a repository's Archify current - detect a newer stable release, read every changelog entry since the installed version, have the release diff reviewed before third-party skill instructions change, upgrade both skills to the newest stable tag in one step, move the archify-action pin to the same release, revalidate docs/architecture.json and deliver the upgrade as one pull request. Use when a user asks whether Archify is up to date, wants to upgrade, update or bump Archify, sees an Archify update notice, or wants a routine maintenance check. | .apm/skills/archify-release-maintenance/SKILL.md |
| archify_release_check.py | Canonical skill | .apm/skills/archify-release-maintenance/scripts/archify_release_check.py |
| SKILL.md | Canonical skill: Diagnose and fix a broken Archify setup in a repository - failed npx skills installs or restores, lock file mismatches, doctor failures, Node.js version problems, unmanaged skill folder conflicts, copies that disagree, agents that do not see the skills, update notices, and archify-action workflow failures or missing pull request comments. Use when an Archify install, restore, upgrade, doctor run or architecture diff workflow fails, or when Archify does not appear or behave as expected in Claude Code, Codex or GitHub Copilot. | .apm/skills/archify-troubleshooting/SKILL.md |
| DESCRIPTION.md | What the pack is for and who uses it. | DESCRIPTION.md |
| LICENSE | License terms. | LICENSE |
| PORTABLE_AGENT_SKILL_PACK_AUTHORING_PROMPT.md | The master prompt this pack was built to. | PORTABLE_AGENT_SKILL_PACK_AUTHORING_PROMPT.md |
| README.md | How to install and use the pack. | README.md |
| VALIDATION_REPORT.md | Executed checks and what remains unverified. | VALIDATION_REPORT.md |
| apm.yml | APM manifest: name, version, targets. | apm.yml |
| capability-map.yml | Vendor compatibility metadata | compatibility/capability-map.yml |
| compatibility-matrix.yml | Vendor compatibility metadata | compatibility/compatibility-matrix.yml |
| optional-skills.yml | Vendor compatibility metadata | compatibility/optional-skills.yml |
| tool-permissions.yml | Vendor compatibility metadata | compatibility/tool-permissions.yml |
| vendor-sources.yml | Vendor compatibility metadata | compatibility/vendor-sources.yml |
| AGENT_INVENTORY.md | Pack contract or inventory | docs/AGENT_INVENTORY.md |
| APPROVAL_MATRIX.md | Pack contract or inventory | docs/APPROVAL_MATRIX.md |
| DESIGN_DECISIONS.md | Pack contract or inventory | docs/DESIGN_DECISIONS.md |
| HANDOFF_CONTRACT.md | Pack contract or inventory | docs/HANDOFF_CONTRACT.md |
| MAINTENANCE.md | Pack contract or inventory | docs/MAINTENANCE.md |
| PROMPT_INVENTORY.md | Pack contract or inventory | docs/PROMPT_INVENTORY.md |
| ROLE_DEFINITION.md | Pack contract or inventory | docs/ROLE_DEFINITION.md |
| SKILL_INVENTORY.md | Pack contract or inventory | docs/SKILL_INVENTORY.md |
| SOURCE_TRACEABILITY.md | Pack contract or inventory | docs/SOURCE_TRACEABILITY.md |
| TOOL_PERMISSION_MATRIX.md | Pack contract or inventory | docs/TOOL_PERMISSION_MATRIX.md |
| drift-guard-workflow.md | Worked example | examples/drift-guard-workflow.md |
| final-completion-report.md | Worked example | examples/final-completion-report.md |
| install-workflow.md | Worked example | examples/install-workflow.md |
| repair-workflow.md | Worked example | examples/repair-workflow.md |
| upgrade-workflow.md | Worked example | examples/upgrade-workflow.md |
| README.md | Hook helper script | hooks/README.md |
| post-archify-work.ps1 | Hook helper script | hooks/post-archify-work.ps1 |
| post-archify-work.sh | Hook helper script | hooks/post-archify-work.sh |
| completion-report.md | Reusable template | templates/completion-report.md |
| handoff.md | Reusable template | templates/handoff.md |
| capability-coverage.yml | Local test or recorded evidence | tests/capability-coverage.yml |
| invalid-completion.json | Local test or recorded evidence | tests/fixtures/invalid-completion.json |
| pins.json | Local test or recorded evidence | tests/fixtures/pins.json |
| valid-completion.json | Local test or recorded evidence | tests/fixtures/valid-completion.json |
| report-contract.yml | Local test or recorded evidence | tests/report-contract.yml |
| skill-coverage.yml | Local test or recorded evidence | tests/skill-coverage.yml |
| test_archify_pack.py | Local test or recorded evidence | tests/test_archify_pack.py |
| trigger-cases.yml | Local test or recorded evidence | tests/trigger-cases.yml |
| completion_contract.py | Pack-specific helper code | tooling/completion_contract.py |

## Build outputs (dist/, not committed)

- copilot-archify-subject-matter-expert.zip: 17 files generated by `apm install --target copilot`
- claude-archify-subject-matter-expert.zip: 17 files generated by `apm install --target claude`
- codex-archify-subject-matter-expert.zip: 11 files generated by `apm install --target codex`
- kiro-archify-subject-matter-expert.zip: 17 files generated by `apm install --target kiro`
- gemini-archify-subject-matter-expert.zip: 14 files generated by `apm install --target gemini`
- agent-skills-archify-subject-matter-expert.zip: 9 files generated by `apm install --target agent-skills`
- archify-subject-matter-expert-canonical.zip, archify-subject-matter-expert-prompt.zip, archify-subject-matter-expert-validation.zip, archify-subject-matter-expert-skills.zip, archify-subject-matter-expert-full-pack.zip, SHA256SUMS.txt
