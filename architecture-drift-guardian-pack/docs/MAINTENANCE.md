# Maintenance

## When the diagram toolkit releases

The agent itself handles releases in the repositories it manages. This pack needs a change only when a release changes something the pack states:

- the install command, the skill names or their folders;
- `doctor` or `validate` output the skills check for;
- the upstream diff action inputs, outputs, Node versions or the `drift-status` values;
- the minimum Node.js version.

Re-run the checks in `docs/SOURCE_TRACEABILITY.md` against the new tag, update the affected skill and `compatibility/vendor-sources.yml`, bump the pack version, and regenerate the root manifest.

## When the skills CLI changes

The pack relies on `add` with a tag URL, `--copy`, `--gitignore`, `--no-telemetry`, `install --frozen-lockfile`, `remove` and `list --json`. Re-run them in a scratch repository after a major release of the `skills` package.

## Checks

```bash
python -m unittest discover -s tests
python ../tooling/validate_pack.py . --install-check
python ../tooling/skill_coverage.py . --check
```
