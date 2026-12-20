"""Offline tests for the diagram toolkit pack's skill scripts and completion contract. No network is used."""
from __future__ import annotations

import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

PACK = Path(__file__).resolve().parent.parent
SKILLS = PACK / ".apm" / "skills"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
TAG_COMMIT = "50e924bcff4a9c89feb831b3ba94539e9cd84f72"


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)  # type: ignore[arg-type]
    spec.loader.exec_module(module)  # type: ignore[union-attr]
    return module


state = load("toolkit_state", SKILLS / "diagram-toolkit-installation" / "scripts" / "toolkit_state.py")
guard = load("write_drift_guard", SKILLS / "diagram-toolkit-ci-drift-guard" / "scripts" / "write_drift_guard.py")
release = load("toolkit_release_check", SKILLS / "diagram-toolkit-release-maintenance" / "scripts" / "toolkit_release_check.py")
contract = load("completion_contract", PACK / "tooling" / "completion_contract.py")


def lock(tag: str = "v3.4.0", commit: str = TAG_COMMIT, pr_tag: str | None = None) -> str:
    entry = {"source": "tt-a1i/archify", "sourceType": "github", "installMode": "copy"}
    return json.dumps({"version": 2, "skills": {
        "archify": {**entry, "ref": tag, "commit": commit, "skillPath": "archify/SKILL.md"},
        "archify-pr": {**entry, "ref": pr_tag or tag, "commit": commit, "skillPath": "archify-pr/SKILL.md"},
    }})


def make_installed(root: Path, version: str = "3.4.0", tag: str = "v3.4.0") -> None:
    for base in (".claude/skills", ".agents/skills"):
        (root / base / "archify").mkdir(parents=True)
        (root / base / "archify-pr").mkdir(parents=True)
        (root / base / "archify" / "skill-release.json").write_text(json.dumps({"version": version}), encoding="utf-8")
    (root / "skills-lock.json").write_text(lock(tag), encoding="utf-8")
    (root / ".gitignore").write_text("# skills:start\n" + "\n".join(state.GITIGNORE_ENTRIES) + "\n# skills:end\n", encoding="utf-8")


def quiet(func, *args):
    with redirect_stdout(io.StringIO()) as out:
        code = func(*args)
    return code, out.getvalue()


class StableTags(unittest.TestCase):
    def test_semver_order_and_candidates_excluded(self):
        output = "\n".join(f"abc\trefs/tags/{t}" for t in ("v3.9.0", "v3.10.0", "v3.11.0-rc.1", "v2.16.0", "latest"))
        self.assertEqual(state.stable_tags(output)[-1], "v3.10.0")
        self.assertNotIn("v3.11.0-rc.1", state.stable_tags(output))
        self.assertEqual(guard.newest_stable(output), "v3.10.0")


class StableChannel(unittest.TestCase):
    MANIFEST = {"schemaVersion": 1, "channel": "stable", "version": "3.4.0", "severity": "normal",
                "summary": "s", "releaseNotes": "https://example.invalid/notes", "source": {"ref": "v3.4.0"}}

    def test_manifest_release_is_preferred(self):
        found = state.latest_release(manifest=self.MANIFEST, use_network=False)
        self.assertEqual(found["tag"], "v3.4.0")
        self.assertEqual(found["source"], "stable-manifest")
        self.assertEqual(found["severity"], "normal")

    def test_channel_details_reach_the_release_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_installed(root, version="3.3.5", tag="v3.3.5")
            report = release.assess(root, "v3.4.0", TAG_COMMIT, {"source": "stable-manifest", "severity": "high"})
            self.assertEqual(report["status"], "update_available")
            self.assertEqual(report["latest"]["severity"], "high")


class InstallState(unittest.TestCase):
    def test_not_installed(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(state.state(Path(tmp), latest=False)["install_state"], "not_installed")

    def test_unmanaged_folder_is_a_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / ".claude/skills/archify").mkdir(parents=True)
            report = state.state(Path(tmp), latest=False)
            self.assertEqual(report["install_state"], "conflict")
            self.assertEqual(report["conflicts"], [".claude/skills/archify"])

    def test_lock_without_folders_needs_restore(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "skills-lock.json").write_text(lock(), encoding="utf-8")
            self.assertEqual(state.state(Path(tmp), latest=False)["install_state"], "restore_needed")

    def test_installed_with_gitignore_and_languages(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_installed(root)
            (root / "src").mkdir()
            for name in ("a.ts", "b.ts", "c.py"):
                (root / "src" / name).write_text("x", encoding="utf-8")
            (root / ".claude/skills/archify/ignored.py").write_text("x", encoding="utf-8")
            report = state.state(root, latest=False)
            self.assertEqual(report["install_state"], "installed")
            self.assertEqual(report["installed_versions"], ["3.4.0"])
            self.assertTrue(report["gitignore_block"])
            self.assertEqual(report["languages"], {"ts": 2, "py": 1})
            self.assertEqual(report["action_language"], "ts")
            self.assertEqual(report["source_root"], "src")

    def test_partial_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_installed(root)
            for name in ("archify", "archify-pr"):
                for path in sorted((root / ".agents/skills" / name).rglob("*"), reverse=True):
                    path.unlink()
                (root / ".agents/skills" / name).rmdir()
            self.assertEqual(state.state(root, latest=False)["install_state"], "partial")


class DriftGuard(unittest.TestCase):
    def write(self, root: Path, *extra: str) -> tuple[int, str]:
        args = ["--repo", str(root), "--toolkit-tag", "v3.4.0", "--pins", str(FIXTURES / "pins.json"), *extra]
        return quiet(guard.main, args)

    def test_every_action_pinned_and_code_analysis(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            code, _ = self.write(root, "--language", "py", "--source-root", "src")
            self.assertEqual(code, 0)
            text = (root / guard.WORKFLOW).read_text(encoding="utf-8")
            self.assertNotIn("@@", text)
            self.assertIn(f"tt-a1i/archify/integrations/github-action@{TAG_COMMIT} # v3.4.0", text)
            self.assertIn("analysis-path: src", text)
            self.assertIn("language: py", text)
            self.assertIn("fail-on-drift: 'false'", text)
            self.assertIn("fetch-depth: 0", text)
            code, out = quiet(guard.main, ["--repo", str(root), "--check"])
            self.assertEqual(code, 0)
            checked = json.loads(out)
            self.assertEqual(len(checked["pins"]), 4)
            self.assertEqual(checked["unpinned"], [])
            try:
                import yaml  # type: ignore
            except ImportError:
                return
            workflow = yaml.safe_load(text)
            self.assertEqual(workflow["permissions"], {"contents": "read", "pull-requests": "write"})

    def test_diagram_only_without_language(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(self.write(root)[0], 0)
            text = (root / guard.WORKFLOW).read_text(encoding="utf-8")
            self.assertNotIn("analysis-path", text)
            self.assertIn("          diagram-path: docs/architecture.json\n          fail-on-drift: 'false'", text)

    def test_gitignore_line_added_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".gitignore").write_text("node_modules", encoding="utf-8")
            self.write(root)
            self.write(root)
            lines = (root / ".gitignore").read_text(encoding="utf-8").splitlines()
            self.assertEqual(lines.count("/.diagram-diff/"), 1)
            self.assertIn("node_modules", lines)

    def test_rejects_unstable_tag_and_unsafe_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(quiet(guard.main, ["--repo", tmp, "--toolkit-tag", "main"])[0], 2)
            self.assertEqual(quiet(guard.main, ["--repo", tmp, "--toolkit-tag", "v3.4.0", "--source-root", "../x"])[0], 2)

    def test_refuses_unresolved_pin(self):
        with tempfile.TemporaryDirectory() as tmp:
            pins = Path(tmp) / "pins.json"
            data = json.loads((FIXTURES / "pins.json").read_text(encoding="utf-8"))
            data["checkout"]["sha"] = None
            pins.write_text(json.dumps(data), encoding="utf-8")
            code, out = quiet(guard.main, ["--repo", tmp, "--toolkit-tag", "v3.4.0", "--pins", str(pins)])
            self.assertEqual(code, 1)
            self.assertIn("checkout", json.loads(out)["unresolved"])
            self.assertFalse((Path(tmp) / guard.WORKFLOW).exists())


class ReleaseCheck(unittest.TestCase):
    def test_current_and_update_available(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_installed(root)
            self.assertEqual(release.assess(root, "v3.4.0", TAG_COMMIT)["status"], "current")
            self.assertEqual(release.assess(root, "v3.10.0", "f" * 40)["status"], "update_available")
            self.assertEqual(release.assess(root, None, None)["status"], "unknown_latest")

    def test_not_installed(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(release.assess(Path(tmp), "v3.4.0", TAG_COMMIT)["status"], "not_installed")

    def test_mixed_tags_are_inconsistent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_installed(root)
            (root / "skills-lock.json").write_text(lock(pr_tag="v3.3.5"), encoding="utf-8")
            report = release.assess(root, "v3.4.0", TAG_COMMIT)
            self.assertEqual(report["status"], "inconsistent")

    def test_folder_version_mismatch_is_inconsistent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_installed(root, version="3.3.5")
            self.assertEqual(release.assess(root, "v3.4.0", TAG_COMMIT)["status"], "inconsistent")

    def test_workflow_pin_must_match_release(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_installed(root)
            quiet(guard.main, ["--repo", str(root), "--toolkit-tag", "v3.4.0", "--pins", str(FIXTURES / "pins.json")])
            self.assertEqual(release.assess(root, "v3.4.0", TAG_COMMIT)["status"], "current")
            path = root / guard.WORKFLOW
            path.write_text(path.read_text(encoding="utf-8").replace(TAG_COMMIT, "a" * 40), encoding="utf-8")
            report = release.assess(root, "v3.4.0", TAG_COMMIT)
            self.assertEqual(report["status"], "inconsistent")
            self.assertTrue(any("pin" in p for p in report["problems"]))


class CompletionContract(unittest.TestCase):
    def test_valid_report(self):
        report = json.loads((FIXTURES / "valid-completion.json").read_text(encoding="utf-8"))
        self.assertEqual(contract.validate_completion(report), [])

    def test_invalid_report(self):
        report = json.loads((FIXTURES / "invalid-completion.json").read_text(encoding="utf-8"))
        errors = contract.validate_completion(report)
        self.assertIn("complete claim requires all criteria passed", errors)
        self.assertIn("complete claim has unverified items", errors)
        self.assertIn("complete install claim requires a passing doctor command check", errors)

    def test_contract_instruction_carries_fallback(self):
        rc = json.loads((PACK / "tests" / "report-contract.yml").read_text(encoding="utf-8"))
        text = (PACK / ".apm" / "instructions" / "diagram-toolkit-subject-matter-expert-contract.instructions.md").read_text(encoding="utf-8")
        self.assertIn(rc["fallback"], text)


if __name__ == "__main__":
    unittest.main()
