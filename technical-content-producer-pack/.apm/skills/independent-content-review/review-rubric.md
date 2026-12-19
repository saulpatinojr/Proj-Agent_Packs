# Review rubric

## Severity

| Severity | Meaning | Examples | Blocks sign-off |
|---|---|---|---|
| Blocker | Publishing would mislead, harm or expose someone | Wrong command that deletes data; invented quote or result; secret or client name in the text; undisclosed sponsorship; copied article | Yes |
| High | A material claim is wrong or unsupported | Wrong limit or flag; preview feature presented as generally available; claim missing from the ledger that the takeaway rests on | Yes |
| Medium | Accuracy or clarity issue a reader would notice | Outdated version number in an aside; ambiguous step; voice rule broken in several places | No, with an exact correction |
| Low | Polish | Weak link text; one AI tell; minor format slip | No |
| Note | Suggestion | A clearer diagram; a better example | No |

## Verdicts

- SIGN_OFF: no blocking finding, nothing material unverified.
- SIGN_OFF_WITH_FIXES: only Medium, Low or Note findings, each with an exact correction the producer applies without another review.
- CHANGES_REQUIRED: any Blocker or High finding, or a material claim unverified. The producer fixes and asks for a second look.

## Per-claim verdicts

verified, corrected, opinion, cut, unverified.

## Sign-off block

```
Reviewer: <agent or person>
Independent: <yes, or no and why>
Date: <YYYY-MM-DD>
Verdict: <verdict>
Unverified: <none, or the list>
```
