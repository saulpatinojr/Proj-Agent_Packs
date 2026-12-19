# Publication blocked: claims cannot be verified

Synthetic example showing an unverified outcome.

## Request

"Write a post on the new managed database's Terraform resource. It just went GA."

## What happened

1. The producer looked for the resource in the provider's official registry documentation and release notes (source-verification-and-citation). The official documentation showed only a preview API template; no generally available Terraform resource was documented.
2. The producer drafted around what was documented and labelled it preview, but three claims the author expected (resource name, arguments, GA status) had no primary source.
3. The reviewer returned CHANGES_REQUIRED with a High finding: the title said GA while the sources said preview.
4. The producer reported back instead of publishing and suggested either waiting for the provider's release notes or reframing the post as a preview walkthrough.

## Completion report

- Status: BLOCKED_ON_SOURCES
- Summary: The draft is prepared, but these claims are not verified against a primary source.
- Outcome: draft held; workboard set to drafting with a refresh date
- Piece: managed-db-terraform; format: blog post; audience: platform engineers; workboard stage: drafting
- Acceptance criteria: every claim sourced (failed); GA status confirmed (unverified)
- Claims: 5 verified, 1 corrected (GA to preview), 3 unverified
- Checks: lint passed; review CHANGES_REQUIRED
- Review: technical-content-reviewer, independent, CHANGES_REQUIRED, one High finding open until sources exist
- Approvals: none requested
- Unverified items: resource name, arguments, GA status
- Risks: publishing now would mislead readers; followups: recheck the provider's release notes in two weeks
