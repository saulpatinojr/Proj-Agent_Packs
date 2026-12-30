# ICM Knowledge Architect — Agent Pack

Pack: `icm-knowledge-architect` v1.0.0 (draft, not yet released)
Agent: `icm-knowledge-architect` — persona Captain Marvel (adoption profile `captainmarvel`); pack-internal file names stay `icm-knowledge-architect` (see docs/DESIGN_DECISIONS.md).
Provenance: Avenger. Work type drives routing; decision authority stays with the receiving specialist and Saul.

Routing matrix: workspace design and structure -> Knowledge Architect; document governance, Diataxis, publication readiness -> Cloud Documentation Archivist; translation -> Knowledge Architect, then Archivist review.

Install shape follows every other pack in Proj-Agent_Packs: `.apm/agents/`, `.apm/instructions/`, `.apm/prompts/`, `.apm/skills/`, `compatibility/`, `docs/`, `examples/`, plus `apm.yml` and `DESCRIPTION.md`, and original structural starters under `starters/` — both `starters/CONTEXT.md` and `starters/AGENTS.md` have shipped.

Start with the agent file and the contract. Route only the skill a task needs.
