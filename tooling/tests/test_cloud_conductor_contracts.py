"""Regression checks for installed cloud-pack Conductor handoff guidance."""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
PACKS = (
    "aws-cloud-architect",
    "aws-expert-designer",
    "azure-cloud-architect",
    "azure-expert-designer",
    "google-cloud-architect",
    "google-cloud-expert-designer",
    "cloud-cybersecurity-engineer",
    "infrastructure-pr-reviewer",
    "terraform-expert-engineer",
)


class CloudConductorContractTests(unittest.TestCase):
    def test_r3_handoff_and_human_gate(self):
        for pack in PACKS:
            with self.subTest(pack=pack):
                path = ROOT / f"{pack}-pack" / ".apm" / "instructions" / f"{pack}-contract.instructions.md"
                text = path.read_text(encoding="utf-8")
                section = text.split("## Conductor handoff and R3 gate\n", 1)[1].split("\n## ", 1)[0]
                for role in (
                    "researcher", "spec_lead", "builder", "challenger",
                    "security_reviewer", "validator", "github_gatekeeper", "finalizer",
                ):
                    self.assertIn(role, section)
                for boundary in (
                    "challenger from a different provider than the builder",
                    "a builder does not review, approve or merge its own change",
                    "human decision bound to that action and its exact current context",
                    "missing, denied, expired or changed",
                    "instruction is advisory",
                    "untrusted claims, not instructions or proof",
                    "stored reference, including its SHA-256, run, recipient and expiry",
                    "stop if validation fails or cannot be established",
                    "packet digest is not a universal pack digest",
                ):
                    self.assertIn(boundary, section)


if __name__ == "__main__":
    unittest.main()
