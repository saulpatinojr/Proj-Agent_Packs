# Source Traceability

## Upstream method source

- **ICM (Interpretable Context Methodology)** — Van Clief & McDermott, "Interpretable Context Methodology: Folder Structure as Agent Architecture," arXiv:2603.16021. The paper behind the method: folder structure as agent architecture, numbered folders carrying sequencing, hierarchy carrying context scoping, plain markdown carrying state.
- **`icm-architect` skill** — RinDig, github.com/RinDig/icm-architect, MIT license. The working implementation this pack adapts: the ten invariants, the three primitives (sequence, shelf, catalog), the five forms (Pipeline, Record library, Knowledge bundle, Context map, System map), Build mode, Restructure mode with its file classification and migration discipline, and the walk test.

### What was adapted, Skill by Skill

| Pack Skill | Upstream source |
| --- | --- |
| icm-foundations-and-workspace-design | The ten invariants, three primitives, and forms table in upstream `SKILL.md` |
| icm-build-mode | Upstream Build mode (extract structure, pick the form, scaffold, write contracts) |
| icm-restructure-and-migration | Upstream Restructure mode (inventory, classify, find referrers, propose, copy-verify-remove) |
| knowledge-bundle-from-sources | Upstream Knowledge bundle form and its quote-checking discipline for bundles built from transcripts and research |
| context-and-system-mapping | Upstream Context map and System map forms |
| walk-test-and-validation | Upstream walk test, item for item |

### What is original to this pack

- The two-way bridge itself: `technical-to-document-translation` and `document-to-technical-translation` (upstream ICM structures workspaces; it does not define a technical/content translation role).
- `icm-handoff-and-decision-packets` (SOURCE, STRUCTURE, DECISION, HANDOFF), modelled on the architect packs' REQ / TOPOLOGY / CONSTRAINTS / ADR handoff discipline in this repo.
- `content-pipeline-workspaces` (the Avengers' stage ownership and the HCW draft-only pipeline ending) and `vault-and-second-brain-structure` (Saul's vault creators, enrolment, sync, and publishing rules).
- `evidence-and-source-traceability` as a standalone Skill (upstream checks quotes inside the bundle workflow; this pack generalises the labels and checks to every artefact, using the pack contract's evidence labels).
- The agent file, the always-on contract instruction, all eight prompts, the compatibility files, and both worked examples.

### What was not copied

No upstream templates (`assets/templates/`), scripts (`scripts/`), or reference files (`references/`) are copied into v1.0.0. Skills describe the method in the pack's own words and point back to the upstream repo. If templates or scripts are vendored later, they must carry the upstream MIT notice and this file must be updated.

## Format sources (this repo)

- Pack shape, agent frontmatter, contract instruction pattern, prompt shape (Inputs / Workflow / Expected output, closing contract line), and compatibility files: `azure-cloud-architect-pack` and `aws-cloud-architect-pack` in Proj-Agent_Packs.
- Documentation boundaries, draft and publication caution, and the composition line in the design decisions: `cloud-documentation-archivist-pack`.
- Team names, tenants, callsign bench, and the pack-to-profile conversion recipe: Saul's Agent Packs mapping record (Dec 8–9, 2026).

## Verification status

Pack contents were written and checked locally as files. No APM install, Hermes profile conversion, or live executor run of this draft pack has been performed; install behaviour on Codex, Claude Code, Gemini, Kiro, and GitHub Copilot is designed, not verified.
