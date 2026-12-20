# diagram-toolkit-subject-matter-expert 1.0.0: artifact catalog

Every file in this pack, with its purpose and location. Contents are in the files themselves.

| ARTIFACT NAME | PURPOSE | LOCATION |
|---|---|---|
| diagram-toolkit-subject-matter-expert.agent.md | Canonical agent: Diagram toolkit subject matter expert that installs the diagram toolkit into any repository the one supported way, verifies it, adds a SHA-pinned architecture drift check to pull requests, keeps it on the newest stable release with reviewed upgrades, and repairs broken setups, with approval-gated pushes and pull requests. | .apm/agents/diagram-toolkit-subject-matter-expert.agent.md |
| diagram-toolkit-upgrade-reviewer.agent.md | Canonical agent: Read-only independent reviewer of a diagram toolkit release before it is installed or upgraded in a repository; reads the changelog and the diff of the skill instructions and CLI, and returns located findings and a proceed, proceed with changes or stop recommendation without editing anything. | .apm/agents/diagram-toolkit-upgrade-reviewer.agent.md |
| diagram-toolkit-subject-matter-expert-contract.instructions.md | Canonical instruction: Approval levels, specialist handoff rules and the completion report format for the Diagram Toolkit Subject Matter Expert pack. Always on; the pack's agents, skills and prompts refer to it. | .apm/instructions/diagram-toolkit-subject-matter-expert-contract.instructions.md |
| add-diagram-drift-guard.prompt.md | Canonical prompt: Add a baseline architecture diagram and a SHA-pinned architecture diff workflow to a GitHub repository | .apm/prompts/add-diagram-drift-guard.prompt.md |
| check-diagram-toolkit-health.prompt.md | Canonical prompt: Check whether a repository's diagram toolkit setup is healthy and on the newest stable release, without changing anything | .apm/prompts/check-diagram-toolkit-health.prompt.md |
| install-diagram-toolkit.prompt.md | Canonical prompt: Install the diagram toolkit into a repository the one supported way, verify it, and prepare the change for review | .apm/prompts/install-diagram-toolkit.prompt.md |
| troubleshoot-diagram-toolkit.prompt.md | Canonical prompt: Diagnose and repair a failed diagram toolkit install, restore, upgrade, doctor run or architecture diff workflow | .apm/prompts/troubleshoot-diagram-toolkit.prompt.md |
| upgrade-diagram-toolkit.prompt.md | Canonical prompt: Upgrade a repository's diagram toolkit to the newest stable release with a reviewed changelog and diff, as one pull request | .apm/prompts/upgrade-diagram-toolkit.prompt.md |
| SKILL.md | Canonical skill: Add the diagram toolkit's architecture drift check to a GitHub repository - a source-backed baseline docs/architecture.json made with the installed core skill, and the upstream diff action workflow pinned to full commit SHAs that compares the diagram on every pull request, adds Code Analysis for TypeScript, JavaScript, Python, Java or Kotlin sources, and posts one sticky report comment without blocking merges. Use when a user wants architecture diffs on pull requests, a CI drift guard, the upstream diff action, or a committed architecture diagram that stays current. | .apm/skills/diagram-toolkit-ci-drift-guard/SKILL.md |
| architecture-diff.workflow.yml | Canonical skill | .apm/skills/diagram-toolkit-ci-drift-guard/scripts/architecture-diff.workflow.yml |
| write_drift_guard.py | Canonical skill | .apm/skills/diagram-toolkit-ci-drift-guard/scripts/write_drift_guard.py |
| SKILL.md | Canonical skill: Install the diagram toolkit (two agent skills published in an upstream GitHub repository) into one repository the single supported way - project scope, pinned to the newest stable release tag, for Claude Code, Codex and GitHub Copilot, with skills-lock.json committed, the skill folders git-ignored, restore instructions in the repository's agent context files, and doctor verification. Use when a user asks to install, add, set up, restore or re-install the diagram toolkit in a repository, or when a clone has skills-lock.json but no toolkit skill folders. | .apm/skills/diagram-toolkit-installation/SKILL.md |
| toolkit_state.py | Canonical skill | .apm/skills/diagram-toolkit-installation/scripts/toolkit_state.py |
| SKILL.md | Canonical skill: Keep a repository's diagram toolkit current - detect a newer stable release, read every changelog entry since the installed version, have the release diff reviewed before third-party skill instructions change, upgrade both skills to the newest stable tag in one step, move the upstream diff action pin to the same release, revalidate docs/architecture.json and deliver the upgrade as one pull request. Use when a user asks whether the diagram toolkit is up to date, wants to upgrade, update or bump the diagram toolkit, sees a diagram toolkit update notice, or wants a routine maintenance check. | .apm/skills/diagram-toolkit-release-maintenance/SKILL.md |
| toolkit_release_check.py | Canonical skill | .apm/skills/diagram-toolkit-release-maintenance/scripts/toolkit_release_check.py |
| SKILL.md | Canonical skill: Diagnose and fix a broken diagram toolkit setup in a repository - failed npx skills installs or restores, lock file mismatches, doctor failures, Node.js version problems, unmanaged skill folder conflicts, copies that disagree, agents that do not see the skills, update notices, and the upstream diff action workflow failures or missing pull request comments. Use when a diagram toolkit install, restore, upgrade, doctor run or architecture diff workflow fails, or when the diagram toolkit does not appear or behave as expected in Claude Code, Codex or GitHub Copilot. | .apm/skills/diagram-toolkit-troubleshooting/SKILL.md |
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
| UPSTREAM_COVERAGE.md | Pack contract or inventory | docs/UPSTREAM_COVERAGE.md |
| drift-guard-workflow.md | Worked example | examples/drift-guard-workflow.md |
| final-completion-report.md | Worked example | examples/final-completion-report.md |
| install-workflow.md | Worked example | examples/install-workflow.md |
| repair-workflow.md | Worked example | examples/repair-workflow.md |
| upgrade-workflow.md | Worked example | examples/upgrade-workflow.md |
| README.md | Hook helper script | hooks/README.md |
| post-toolkit-work.ps1 | Hook helper script | hooks/post-toolkit-work.ps1 |
| post-toolkit-work.sh | Hook helper script | hooks/post-toolkit-work.sh |
| completion-report.md | Reusable template | templates/completion-report.md |
| handoff.md | Reusable template | templates/handoff.md |
| capability-coverage.yml | Local test or recorded evidence | tests/capability-coverage.yml |
| invalid-completion.json | Local test or recorded evidence | tests/fixtures/invalid-completion.json |
| pins.json | Local test or recorded evidence | tests/fixtures/pins.json |
| valid-completion.json | Local test or recorded evidence | tests/fixtures/valid-completion.json |
| report-contract.yml | Local test or recorded evidence | tests/report-contract.yml |
| skill-coverage.yml | Local test or recorded evidence | tests/skill-coverage.yml |
| test_diagram_toolkit_pack.py | Local test or recorded evidence | tests/test_diagram_toolkit_pack.py |
| trigger-cases.yml | Local test or recorded evidence | tests/trigger-cases.yml |
| completion_contract.py | Pack-specific helper code | tooling/completion_contract.py |

## Build outputs (dist/, not committed)

- copilot-diagram-toolkit-subject-matter-expert.zip: 17 files generated by `apm install --target copilot`
- claude-diagram-toolkit-subject-matter-expert.zip: 17 files generated by `apm install --target claude`
- codex-diagram-toolkit-subject-matter-expert.zip: 11 files generated by `apm install --target codex`
- kiro-diagram-toolkit-subject-matter-expert.zip: 17 files generated by `apm install --target kiro`
- gemini-diagram-toolkit-subject-matter-expert.zip: 14 files generated by `apm install --target gemini`
- agent-skills-diagram-toolkit-subject-matter-expert.zip: 9 files generated by `apm install --target agent-skills`
- diagram-toolkit-subject-matter-expert-canonical.zip, diagram-toolkit-subject-matter-expert-prompt.zip, diagram-toolkit-subject-matter-expert-validation.zip, diagram-toolkit-subject-matter-expert-skills.zip, diagram-toolkit-subject-matter-expert-full-pack.zip, SHA256SUMS.txt
