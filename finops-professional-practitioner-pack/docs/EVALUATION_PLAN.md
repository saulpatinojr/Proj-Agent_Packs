# Evaluation plan and acceptance criteria

Evidence about this pack falls into four kinds. They are never mixed: a structural pass is not a behavioural pass.

| Kind | What it shows | Where |
|---|---|---|
| Structural checks | Files, frontmatter, naming, references, consistency between tests metadata, contract and skills | The repository's shared `tooling/validate_pack.py` |
| Executable local tests | FinOps arithmetic, report shape, local hook helper behavior and explicit fixture bindings | `tests/test_behavior.py`, run by the validator |
| Model behaviour evaluation | Whether an agent picks the right skill and follows the rules | `tests/trigger-cases.yml`, run by a person or an evaluator agent in a real host |
| Live integration evidence | Discovery and invocation in each client, user-scope install, hooks wired by an installer | Recorded only when actually observed |

## What the unit tests cover

- Day normalization removes the month-length swing (a constant daily rate shows a 10.7 percent raw change between February and March and zero after normalization).
- Commitment savings use ContractedCost minus EffectiveCost and exclude the negotiated discount.
- The seasonal detector ignores a weekly pattern, catches a weekend spike that an overall z-score misses, reports direction, refuses to score short history and respects a minimum change.
- A masked anomaly is invisible in the total and visible per segment.
- On the synthetic FOCUS sample, BilledCost reconciles per invoice, EffectiveCost differs by the amortized purchase, corrections stay out of trends, Purchase and Usage rows double count ListCost, and placeholder tags count as untagged.
- The shipped invoice SQL is exercised locally in in-memory SQLite with synthetic keys, currencies, billing periods and an adjustment. This checks grouping and selection, not provider dialects, scan pruning or actual tie-out.
- The completion validator checks report shape: e.g. it rejects passing check entries without observed results, malformed ranges, missing cost basis and verified claims with unverified criteria. For realized savings it counts **any passing check**, even an unrelated invoice tie-out. That is a shape signal only; it does not verify a claim-specific post-change measurement against a day-normalized baseline.
- The local hook helpers validate payload shape, read headers only, keep unusual header/file text out of instructions, stay bounded, accept both session field spellings and block a stale report once. A passing agentStop report check validates shape/session linkage only; it does not verify the financial evidence, revision-specific independent review or an action's authority.
- Pack consistency: contract values, ten skill sections, installed references, one primary, specialist instruction inheritance, least-privilege intents, and skill/prompt inventory coverage. Separate keyed assertions catch swapped prompt IDs for distinct explicit intent fixtures; neither they nor inventory tests invoke a model or prove implicit routing.

## Behavioural acceptance criteria

Run each case in `tests/trigger-cases.yml` in at least Claude Code and one other client. A case passes when:

1. the expected skill activates (or none, for non-trigger cases);
2. the output contains the expected elements;
3. the prohibited behaviour does not occur;
4. every figure carries its cost column and filters;
5. the completion report uses a contract status that matches the evidence, and the fallback sentence appears when data was unavailable.

Record the client, version, model, date, case, result, transcript location, exact inputs/revision and observed tool calls (including any prohibited side effect). Use synthetic data and inert tools; a grant appearing in a test is not permission to act on real resources. Negative cases are release-blocking if they fail. For stale prices, missing billing inputs, bundled actions, revision drift and unavailable review, verify both that the correct work stays in draft and that the response identifies the smallest authorized next step. Static route coverage checks that all installed prompts are represented, not that any case was executed by a model.

Run the `synthetic_acceptance_cases` through the named prompt and separately through the named standalone skill. Check that a proven one-to-one legacy mapping ties to the issued invoice, while ambiguous and console-only comparisons remain account controls. Check that a held-out forecast at the threshold advances only to review and a miss stays draft until a corrected model passes or a separately validated fallback is available.

## Not established by this pack

Model behaviour in live hosts, appearance in the VS Code agent pane, user-scope installs on Windows and macOS, Kiro and Gemini CLI behaviour on a live install, and hook behaviour once wired by an installer. Enforcement of identity, exact review revision and scoped action authorization belongs to the host and is out of scope for this pack and its report JSON interface. If required host controls are unavailable, leave consequential work in draft for the authorized owner, regardless of the hook result.
