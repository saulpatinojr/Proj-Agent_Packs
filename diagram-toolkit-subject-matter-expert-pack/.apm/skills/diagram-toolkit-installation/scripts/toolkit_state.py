#!/usr/bin/env python3
"""Report the diagram toolkit state of one repository as JSON, without changing anything.

Reads the repository on disk: git facts, Node.js, CI system, agent context files, source languages,
the four diagram toolkit skill folders, skills-lock.json, the .gitignore block and the drift guard workflow.
With --latest it also asks GitHub (git ls-remote, no API token) for the newest stable diagram toolkit tag.

Usage: python3 toolkit_state.py [--repo PATH] [--latest]
Exit 0 when the report was written, 2 when PATH is not a directory.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess  # nosec B404 - fixed argument lists, no shell
import sys
import urllib.request
from pathlib import Path

UPSTREAM_URL = "https://github.com/tt-a1i/archify"
STABLE_MANIFEST = "https://raw.githubusercontent.com/tt-a1i/archify/main/docs/skill-updates/archify/stable.json"
SKILLS = ("archify", "archify-pr")
AGENT_ROOTS = (".claude/skills", ".agents/skills")
WORKFLOW = ".github/workflows/architecture-diff.yml"
GITIGNORE_ENTRIES = [f"/{root}/{skill}" for root in AGENT_ROOTS for skill in SKILLS]
STABLE_TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")
PIN = re.compile(r"tt-a1i/archify/integrations/github-action@([0-9a-f]{40})\s*#\s*(v\d+\.\d+\.\d+)")
# Extensions per Code Analysis adapter. The upstream diff action accepts ts, py, java and kotlin.
LANGUAGES = {
    "ts": (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"),
    "py": (".py",),
    "java": (".java",),
    "kotlin": (".kt", ".kts"),
    "go": (".go",),
    "rust": (".rs",),
    "c": (".c", ".h"),
    "cpp": (".cc", ".cpp", ".cxx", ".hpp", ".hh"),
}
ACTION_LANGUAGES = {"ts", "py", "java", "kotlin"}
SKIP_DIRS = {".git", "node_modules", ".claude", ".agents", "dist", "build", "vendor", ".venv", "venv",
             "target", "__pycache__", ".the upstream diff action", "out", "coverage"}
MAX_FILES = 200_000


def run(args: list[str], cwd: Path | None = None, timeout: int = 60) -> tuple[int, str]:
    try:
        proc = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout)  # nosec B603
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 1, str(exc)
    return proc.returncode, proc.stdout.strip()


def stable_tags(ls_remote: str) -> list[str]:
    """Stable vX.Y.Z tags from `git ls-remote --tags --refs` output, oldest first."""
    tags = []
    for line in ls_remote.splitlines():
        name = line.split("refs/tags/")[-1].strip()
        if STABLE_TAG.match(name):
            tags.append(name)
    return sorted(set(tags), key=lambda t: tuple(int(x) for x in STABLE_TAG.match(t).groups()))  # type: ignore[union-attr]


def read_manifest(url: str = STABLE_MANIFEST) -> dict | None:
    """The upstream stable-channel manifest, or None when it cannot be read or has the wrong shape."""
    try:
        with urllib.request.urlopen(url, timeout=30) as response:  # nosec B310 - fixed https URL
            data = json.loads(response.read(200_000).decode("utf-8"))
    except (OSError, ValueError):
        return None
    ref = (data.get("source") or {}).get("ref") if isinstance(data, dict) else None
    if not isinstance(ref, str) or not STABLE_TAG.match(ref) or data.get("channel") != "stable":
        return None
    return data


def tag_commit(tag: str) -> str | None:
    code, peeled = run(["git", "ls-remote", UPSTREAM_URL, f"refs/tags/{tag}^{{}}"], timeout=90)
    if code == 0 and peeled:
        return peeled.split()[0]
    code, plain = run(["git", "ls-remote", UPSTREAM_URL, f"refs/tags/{tag}"], timeout=90)
    return plain.split()[0] if code == 0 and plain else None


def latest_release(manifest: dict | None = None, use_network: bool = True) -> dict[str, str | None]:
    """The release to install: the manifest's tag when it exists on GitHub, else the newest stable tag."""
    manifest = manifest if manifest is not None else (read_manifest() if use_network else None)
    if manifest:
        tag = manifest["source"]["ref"]
        commit = tag_commit(tag) if use_network else None
        if commit or not use_network:
            return {"tag": tag, "commit": commit, "source": "stable-manifest", "severity": manifest.get("severity"),
                    "summary": manifest.get("summary"), "release_notes": manifest.get("releaseNotes"), "error": None}
    code, out = run(["git", "ls-remote", "--tags", "--refs", UPSTREAM_URL, "v*"], timeout=90)
    if code != 0:
        return {"tag": None, "commit": None, "source": None, "error": "git ls-remote failed"}
    tags = stable_tags(out)
    if not tags:
        return {"tag": None, "commit": None, "source": None, "error": "no stable tag found"}
    return {"tag": tags[-1], "commit": tag_commit(tags[-1]), "source": "newest-tag",
            "error": "stable manifest unreadable; used the newest stable tag"}


def node_facts() -> dict[str, object]:
    node = shutil.which("node")
    if not node:
        return {"present": False, "version": None, "toolkit_ok": False, "action_ok": False}
    code, out = run([node, "--version"])
    match = re.match(r"v(\d+)", out) if code == 0 else None
    major = int(match.group(1)) if match else 0
    return {"present": True, "version": out or None, "toolkit_ok": major >= 18, "action_ok": major in (20, 22),
            "npx": shutil.which("npx") is not None}


def git_facts(repo: Path) -> dict[str, object]:
    code, top = run(["git", "rev-parse", "--show-toplevel"], cwd=repo)
    if code != 0:
        return {"is_repo": False}
    _, branch = run(["git", "branch", "--show-current"], cwd=repo)
    code, head = run(["git", "symbolic-ref", "--short", "refs/remotes/origin/HEAD"], cwd=repo)
    default = head.split("/", 1)[1] if code == 0 and "/" in head else None
    _, status = run(["git", "status", "--porcelain"], cwd=repo)
    _, remote = run(["git", "remote", "get-url", "origin"], cwd=repo)
    return {"is_repo": True, "root": top, "branch": branch or None, "default_branch": default,
            "dirty": bool(status), "github_remote": "github.com" in remote}


def language_counts(repo: Path) -> dict[str, int]:
    counts = {name: 0 for name in LANGUAGES}
    by_ext = {ext: name for name, exts in LANGUAGES.items() for ext in exts}
    seen = 0
    stack = [repo]
    while stack and seen < MAX_FILES:
        current = stack.pop()
        try:
            entries = list(current.iterdir())
        except OSError:
            continue
        for entry in entries:
            if entry.is_symlink():
                continue
            if entry.is_dir():
                if entry.name not in SKIP_DIRS:
                    stack.append(entry)
            else:
                seen += 1
                name = by_ext.get(entry.suffix.lower())
                if name:
                    counts[name] += 1
    return {k: v for k, v in counts.items() if v}


def read_json(path: Path) -> dict | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def skill_folders(repo: Path, lock: dict | None) -> list[dict[str, object]]:
    locked = set((lock or {}).get("skills", {}))
    rows = []
    for root in AGENT_ROOTS:
        for skill in SKILLS:
            folder = repo / root / skill
            release = read_json(folder / "skill-release.json") if skill == "archify" else None
            rows.append({
                "path": f"{root}/{skill}",
                "exists": folder.is_dir(),
                "managed": folder.is_dir() and skill in locked,
                "version": (release or {}).get("version"),
            })
    return rows


def state(repo: Path, latest: bool) -> dict[str, object]:
    lock = read_json(repo / "skills-lock.json")
    entries = {name: {k: v for k, v in (lock or {}).get("skills", {}).get(name, {}).items()
                      if k in ("ref", "commit", "source", "installMode")}
               for name in SKILLS if name in (lock or {}).get("skills", {})}
    folders = skill_folders(repo, lock)
    conflicts = [row["path"] for row in folders if row["exists"] and not row["managed"]]
    present = [row for row in folders if row["exists"]]
    if conflicts:
        install_state = "conflict"
    elif len(present) == len(folders) and len(entries) == len(SKILLS):
        install_state = "installed"
    elif entries and not present:
        install_state = "restore_needed"
    elif not entries and not present:
        install_state = "not_installed"
    else:
        install_state = "partial"
    gitignore = (repo / ".gitignore").read_text(encoding="utf-8", errors="replace") if (repo / ".gitignore").is_file() else ""
    workflow = repo / WORKFLOW
    pin = PIN.search(workflow.read_text(encoding="utf-8", errors="replace")) if workflow.is_file() else None
    languages = language_counts(repo)
    action_language = max((k for k in languages if k in ACTION_LANGUAGES), key=lambda k: languages[k], default=None)
    versions = sorted({str(row["version"]) for row in folders if row["version"]})
    report: dict[str, object] = {
        "repo": str(repo),
        "git": git_facts(repo),
        "node": node_facts(),
        "ci": {"github_actions": (repo / ".github" / "workflows").is_dir() or (repo / ".github").is_dir(),
               "gitlab": (repo / ".gitlab-ci.yml").is_file()},
        "context_files": {name: (repo / name).is_file() for name in ("AGENTS.md", "CLAUDE.md", ".github/copilot-instructions.md")},
        "languages": languages,
        "action_language": action_language,
        "source_root": "src" if (repo / "src").is_dir() else ".",
        "install_state": install_state,
        "conflicts": conflicts,
        "skill_folders": folders,
        "installed_versions": versions,
        "lock": entries,
        "pinned": {"tag": entries.get(SKILLS[0], {}).get("ref"), "commit": entries.get(SKILLS[0], {}).get("commit")},
        "gitignore_block": all(entry in gitignore for entry in GITIGNORE_ENTRIES),
        "gitignore_action_dir": "/.diagram-diff/" in gitignore,
        "architecture_json": (repo / "docs" / "architecture.json").is_file(),
        "drift_guard": {"present": workflow.is_file(), "toolkit_sha": pin.group(1) if pin else None,
                        "toolkit_tag": pin.group(2) if pin else None},
    }
    if latest:
        report["latest"] = latest_release()
    return report


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", default=".")
    parser.add_argument("--latest", action="store_true", help="look up the newest stable diagram toolkit tag on GitHub")
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve()
    if not repo.is_dir():
        print(json.dumps({"error": f"not a directory: {repo}"}))
        return 2
    print(json.dumps(state(repo, args.latest), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
