---
name: walk-test-and-validation
description: Validates an ICM workspace with the walk test — a fresh agent with no memory must orient, act, and report status from the files alone — plus link, contract, and size checks.
---

# Walk Test and Validation

Use to validate any workspace this pack builds, restructures, or is asked to judge. No workspace is complete until this runs, or its failures are listed as unresolved risks.

> Adaptation note: the walk test is adapted from the MIT-licensed `icm-architect` skill by RinDig (github.com/RinDig/icm-architect), implementing ICM (Van Clief & McDermott, arXiv:2603.16021).

## The walk test

Walk the workspace cold, as an agent with no memory:

- Open the root. Can you answer *where am I* and *where do I go for the current task* within the entry file plus at most two more reads?
- Pick any working folder. Does its contract name exact input paths, the job, the output, and the check?
- Can you state status purely from what exists on disk, including any check verdicts?
- Is any routing file carrying content? If the file was created in this build, move it to a shelf and leave a pointer; if it pre-dates the build, the build-mode move gate applies — propose the move, never execute it.
- Is any fact stored in two places? Pick one home; link from the other.
- Does every link and every contract input path inside the tree resolve? (Upstream ships an optional standard-library Python link checker a workspace may copy into `_tools/`; with no script, follow the links manually.)
- Does one contract plus its inputs stay under about 8,000 tokens?
- Is every broken invariant explained where it breaks?

Then run the chosen form's own checks (below). If a step fails, fix the structure — by splitting files or editing contracts — not by explaining more. Moving a file that pre-dates the build is never a walk-test fix; it goes through the build-mode move gate (creator identification plus an approved migration map).

## Form checks

Run the checks for the form the workspace uses; a failure stops the run at that stage.

| Form | Checks |
| --- | --- |
| Pipeline | Every stage is a numbered folder with a `CONTEXT.md` naming inputs, process, outputs, and a real check; factory material sits apart from per-run product; one run is one copy of the pipeline; the last stage produces a checked draft and stops — publishing is outside the workspace. |
| Record library | Every record is a same-shaped copy of one template on a shelf; each record names its own state and source; the shelf catalog points down and stores no content; no template is edited in place to make one run work. |
| Knowledge bundle | Every source has a source record (origin, date, speaker or author, location); every quote is checked against its source or labelled not-verified; keep-out material is listed and never extracted; the catalog index points down and stores no content. |
| Context map | Every node states what it consumes, what it produces, and who owns it; every link is labelled observed, inferred, or not-verified; the impact index answers the change question; the snapshot date is stated; the mapping pass restructured nothing. |
| System map | Nouns and verbs are kept in separate shelves; the impact index covers every node inside the boundary; a three-node spot check confirms links against the real tree; out-of-scope areas are stated. |

## Also check

- Factory and product are apart; templates are copied, not edited in place.
- Each stage's check is named and is a person, a script, or a small model — never "review later."
- The completion report's evidence labels match what was actually checked. A check that did not run is reported as not run.

## Output contract

- A pass/fail record per walk test item, with the file and line or path behind each failure.
- The fixes applied, or the failures carried into the completion report as unresolved risks.
- Never report a pass for a test that was not executed.
