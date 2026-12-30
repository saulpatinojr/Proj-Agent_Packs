---
description: "Run the ICM walk test on a workspace and report pass or fail per item, with the file behind each failure"
agent: icm-knowledge-architect
---

# Walk test a workspace

## Inputs

The workspace to validate, and the task to walk it with ("where do I go for task X"). If no task is named, walk it with the most common task its entry file names. The test is read-only unless the user asks for fixes.

## Workflow

1. Apply `walk-test-and-validation`: walk the workspace cold — entry file plus at most two more reads to orient; a contract picked at random naming exact inputs, the job, the output, and the check; status stated from disk alone.
2. Check that no routing file carries content, no fact lives in two places, every link and contract input resolves, and one contract plus its inputs stays under about 8,000 tokens.
3. Run the chosen form's own checks, and check the factory/product split and that every stage names a real check.
4. Report per item. Fix only if asked: fix structure by moving or splitting files, not by explaining more.

## Expected output

- A pass/fail record per walk test item, with the path behind each failure.
- Fixes applied, if authorised, or failures carried as unresolved risks.
- A completion report. Never report a pass for a test that was not executed.

Follow the `icm-knowledge-architect-contract` instruction: report every contract section, label evidence, and state what was not verified. No moving, renaming, removing, enrolling, syncing, publishing, or creating external artifacts without explicit named-item approval from Saul.
