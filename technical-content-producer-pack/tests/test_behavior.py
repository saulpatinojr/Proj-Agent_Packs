"""Offline tests for the pack's helpers and contracts. No network, CMS, account or host session."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "tooling")]
from completion_contract import (CLAIM_VERDICTS, FALLBACK, REQUIRED, REVIEW_VERDICTS, STATUSES,  # noqa: E402
                                 validate_completion)
from content_lint import PLACEHOLDER, lint, preflight, profile_rules  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures"
WORKSPACE = FIXTURES / "workspace"
APM = ROOT / ".apm"
CONTRACT = APM / "instructions" / "technical-content-producer-contract.instructions.md"
SKILLS = sorted(p for p in (APM / "skills").iterdir() if p.is_dir())
PROMPTS = sorted((APM / "prompts").glob("*.prompt.md"))
PRIMARY = "technical-content-producer"
REVIEWER = "technical-content-reviewer"
SECTIONS = ["Purpose and activation", "Scope and exclusions", "Required inputs", "Dependencies and tools", "Workflow",
            "Output", "Validation", "Failure handling and escalation", "Permissions and guardrails", "Workflow connection"]


def frontmatter(path: Path) -> tuple[dict[str, str], str]:
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", path.read_text(encoding="utf-8"), re.S)
    fields = dict(re.findall(r"^([A-Za-z_][\w-]*):[ \t]*(.*)$", match.group(1), re.M))
    return {k: v.strip().strip("\"'") for k, v in fields.items()}, match.group(2)


def load(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


class CompletionContractTests(unittest.TestCase):
    def test_valid_report_conforms(self):
        self.assertEqual([], validate_completion(load("tests/fixtures/valid-completion.json")))

    def test_invalid_report_names_every_broken_rule(self):
        errors = validate_completion(load("tests/fixtures/invalid-completion.json"))
        for rule in ("fallback_missing", "verified_requires_all_criteria_passed", "verified_requires_no_unverified_claim",
                     "verified_requires_executed_passing_checks", "verified_requires_sign_off",
                     "verified_requires_findings_resolved", "verified_requires_blocking_findings_fixed",
                     "verified_requires_empty_unverified"):
            self.assertIn(rule, errors)

    def test_unverified_claim_is_allowed_when_status_is_honest_and_fallback_is_stated(self):
        report = load("tests/fixtures/invalid-completion.json")
        report.update(status="PREPARED_NOT_VERIFIED", summary=FALLBACK)
        self.assertEqual([], validate_completion(report))

    def test_missing_fields_and_bad_values_are_reported(self):
        self.assertIn("missing_review", validate_completion({"status": "VERIFIED_COMPLETE"}))
        self.assertEqual(["report_not_object"], validate_completion(["not", "an", "object"]))
        report = load("tests/fixtures/valid-completion.json")
        report["status"] = "PUBLISHED"
        self.assertIn("status_invalid", validate_completion(report))

    def test_contract_constants_match_report_contract(self):
        rc = load("tests/report-contract.yml")
        self.assertEqual(rc["statuses"], STATUSES)
        self.assertEqual(rc["required_fields"], REQUIRED)
        self.assertEqual(rc["claim_verdicts"], CLAIM_VERDICTS)
        self.assertEqual(rc["review_verdicts"], REVIEW_VERDICTS)
        self.assertEqual(rc["fallback"], FALLBACK)
        self.assertIn(FALLBACK, CONTRACT.read_text(encoding="utf-8"))


class DraftLintTests(unittest.TestCase):
    def test_clean_draft_passes(self):
        result = lint(WORKSPACE / "drafts" / "good-post.md", WORKSPACE)
        self.assertTrue(result["valid"], result["errors"])
        self.assertEqual([], result["warnings"])

    def test_bad_draft_fails_on_every_rule_it_breaks(self):
        rules = {e["rule"].split(":")[0] for e in lint(WORKSPACE / "drafts" / "bad-post.md", WORKSPACE)["errors"]}
        for rule in ("front_matter_title_missing", "placeholder_left", "banned_phrase", "long_dash",
                     "under_min_words", "under_min_headings", "closing_section_missing", "ledger_missing"):
            self.assertIn(rule, rules)

    def test_machine_tells_are_warnings_not_errors(self):
        result = lint(WORKSPACE / "drafts" / "bad-post.md", WORKSPACE)
        self.assertTrue(any(w["rule"].startswith("machine_tell:") for w in result["warnings"]))

    def test_code_blocks_are_not_linted_as_prose(self):
        with tempfile.TemporaryDirectory() as tmp:
            draft = Path(tmp) / "code.md"
            draft.write_text("---\ntitle: x\n---\n\n```text\nTODO in code is fine\n```\n", encoding="utf-8")
            rules = [e["rule"] for e in lint(draft, Path(tmp))["errors"]]
            self.assertNotIn("placeholder_left", rules)

    def test_site_module_tags_are_not_placeholders(self):
        self.assertIsNone(PLACEHOLDER.search('<module type="callout" align="left">'))
        self.assertIsNone(PLACEHOLDER.search("</module>"))
        self.assertIsNotNone(PLACEHOLDER.search("<author's display name>"))

    def test_profile_rules_read_from_the_template_shape(self):
        rules = profile_rules((WORKSPACE / ".content-studio" / "publication-profile.md").read_text(encoding="utf-8"))
        self.assertEqual(["game changer", "best-in-class"], rules["banned"])
        self.assertEqual((120, 2, True, "## TL;DR"),
                         (rules["min_words"], rules["min_headings"], rules["no_long_dashes"], rules["closing"]))

    def test_unfilled_template_lines_are_not_rules(self):
        rules = profile_rules("- Banned phrases: <list>\n- Required closing section: <...>\n")
        self.assertEqual(([], ""), (rules["banned"], rules["closing"]))

    def test_preflight_reports_names_and_counts_only(self):
        result = preflight(WORKSPACE)
        self.assertEqual(["voice-profile.md", "workboard.md"], result["missing"])
        self.assertEqual(1, result["ledgers"])
        self.assertNotIn("Banned", json.dumps(result))

    def test_cli_exit_codes(self):
        tool = ROOT / "tooling" / "content_lint.py"
        good = subprocess.run([sys.executable, "-I", str(tool), "lint", "--draft", str(WORKSPACE / "drafts" / "good-post.md"),
                               "--root", str(WORKSPACE)], capture_output=True, text=True)
        bad = subprocess.run([sys.executable, "-I", str(tool), "lint", "--draft", str(WORKSPACE / "drafts" / "bad-post.md"),
                              "--root", str(WORKSPACE)], capture_output=True, text=True)
        self.assertEqual((0, 1), (good.returncode, bad.returncode))


class PackContentTests(unittest.TestCase):
    def test_every_skill_has_every_section(self):
        for skill in SKILLS:
            _, body = frontmatter(skill / "SKILL.md")
            headings = set(re.findall(r"^## (.+)$", body, re.M))
            self.assertEqual([], [s for s in SECTIONS if s not in headings], skill.name)

    def test_every_prompt_targets_the_primary_and_cites_the_contract(self):
        for prompt in PROMPTS:
            fm, body = frontmatter(prompt)
            self.assertEqual(PRIMARY, fm.get("agent"), prompt.name)
            self.assertIn("technical-content-producer-contract", body, prompt.name)

    def test_skills_named_in_agents_and_prompts_exist(self):
        names = {s.name for s in SKILLS}
        hyphenated = re.compile(r"\b[a-z]+(?:-[a-z]+){2,}\b")
        for path in [*PROMPTS, *(APM / "agents").glob("*.agent.md")]:
            text = path.read_text(encoding="utf-8")
            for word in hyphenated.findall(text):
                if word.endswith(("-producer", "-reviewer", "-contract")) or word in ("not-hands-on",):
                    continue
                if any(word.startswith(prefix) for prefix in ("source-verification", "content-", "voice-", "technical-",
                                                              "editorial", "product-", "newsletter", "podcast", "visual-",
                                                              "publication-", "independent-")):
                    self.assertIn(word, names, f"{path.name}: {word}")

    def test_reviewer_is_read_only_and_never_edits(self):
        fm, body = frontmatter(APM / "agents" / f"{REVIEWER}.agent.md")
        self.assertEqual("false", fm["user-invocable"])
        for tool in ("Write", "Edit", "Bash", "Agent", "mcp__*"):
            self.assertIn(tool, fm["disallowedTools"].split(", "))
        self.assertNotIn("WebFetch", fm["disallowedTools"])
        self.assertIn("never with sentences of the unpublished draft", body)

    def test_contract_names_every_level_two_publishing_action(self):
        text = CONTRACT.read_text(encoding="utf-8")
        for action in ("publishing, scheduling or unpublishing", "sending a newsletter", "uploading to a CMS",
                       "contacting a guest"):
            self.assertIn(action, text)


if __name__ == "__main__":
    unittest.main()
