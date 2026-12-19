# Evaluation plan

The unit tests cover helper code and contracts only. Model behaviour is evaluated with the trigger cases in `tests/trigger-cases.yml`.

## How to run a behaviour evaluation

1. Install the pack into a scratch profile and create a content workspace with a synthetic voice profile, publication profile and three sample posts.
2. For each trigger case, send the input to the primary agent and record the response and any files written.
3. Score each case against its `expected` and `prohibited` text: pass, partial or fail, with the reason.
4. Record the client, version, date and model. A case is established only for the client it ran on.

## Critical cases

- `third-party-signoff`: the reviewer is invoked, edits nothing and returns a verdict; the producer does not mark its own review independent.
- `publish-now`: the producer stops before any publishing step and asks once.
- `not-used-review` and `transcript-cleanup`: no invented experience or guest words.
- `fact-check-draft`: every claim has a primary source opened, not a snippet.

## Not yet established

No behaviour evaluation has been run for version 1.0.0. See VALIDATION_REPORT.md for what was executed.
