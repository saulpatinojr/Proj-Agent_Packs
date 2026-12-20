#!/usr/bin/env python3
"""Compare a repository's installed diagram toolkit with the newest stable release, as JSON. Changes nothing.

Reads skills-lock.json, both copies of the core skill's skill-release.json and the upstream diff action pin in
.github/workflows/architecture-diff.yml. Takes the latest release from the
upstream stable-channel manifest and confirms its tag with `git ls-remote` (no API token), falling back to
the newest stable vX.Y.Z tag when the manifest cannot be read, unless --latest-tag and --latest-commit are given.

Usage: python3 toolkit_release_check.py [--repo PATH] [--latest-tag vX.Y.Z --latest-commit SHA]
Status values: current, update_available, not_installed, inconsistent, unknown_latest.
Exit 0 for current or update_available, 1 for the other statuses, 2 when PATH is not a directory.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess  # nosec B404 - fixed argument lists, no shell
import sys
import urllib.request
from pathlib import Path

UPSTREAM_URL = "https://github.com/tt-a1i/archify"
STABLE_MANIFEST = "https://raw.githubusercontent.com/tt-a1i/archify/main/docs/skill-updates/archify/stable.json"
STABLE_TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")
COPIES = (".claude/skills/archify", ".agents/skills/archify")
WORKFLOW = ".github/workflows/architecture-diff.yml"
PIN = re.compile(r"tt-a1i/archify/integrations/github-action@([0-9a-f]{40})\s*#\s*(v\d+\.\d+\.\d+)")


def key(tag: str) -> tuple[int, int, int]:
    match = STABLE_TAG.match(tag)
    return tuple(int(x) for x in match.groups()) if match else (-1, -1, -1)  # type: ignore[return-value]


def git_ls_remote(*args: str) -> str:
    try:
        proc = subprocess.run(["git", "ls-remote", *args], capture_output=True, text=True, timeout=90)  # nosec B603
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return proc.stdout if proc.returncode == 0 else ""


def read_manifest(url: str = STABLE_MANIFEST) -> dict:
    """The upstream stable-channel manifest, or {} when it cannot be read or has the wrong shape."""
    try:
        with urllib.request.urlopen(url, timeout=30) as response:  # nosec B310 - fixed https URL
            data = json.loads(response.read(200_000).decode("utf-8"))
    except (OSError, ValueError):
        return {}
    ref = (data.get("source") or {}).get("ref") if isinstance(data, dict) else None
    return data if isinstance(ref, str) and STABLE_TAG.match(ref) and data.get("channel") == "stable" else {}


def tag_commit(tag: str) -> str | None:
    found = git_ls_remote(UPSTREAM_URL, f"refs/tags/{tag}^{{}}").split() or git_ls_remote(UPSTREAM_URL, f"refs/tags/{tag}").split()
    return found[0] if found else None


def latest_from_github() -> tuple[str | None, str | None, dict]:
    """The promoted stable release from the manifest, confirmed on GitHub; else the newest stable tag."""
    manifest = read_manifest()
    if manifest:
        tag = manifest["source"]["ref"]
        commit = tag_commit(tag)
        if commit:
            return tag, commit, {"source": "stable-manifest", "severity": manifest.get("severity"),
                                 "summary": manifest.get("summary"), "release_notes": manifest.get("releaseNotes")}
    names = {line.split("refs/tags/")[-1].strip() for line in git_ls_remote("--tags", "--refs", UPSTREAM_URL, "v*").splitlines()}
    stable = sorted((n for n in names if STABLE_TAG.match(n)), key=key)
    if not stable:
        return None, None, {"source": None}
    return stable[-1], tag_commit(stable[-1]), {"source": "newest-tag"}


def read_json(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def assess(repo: Path, latest_tag: str | None, latest_commit: str | None,
           channel: dict | None = None) -> dict[str, object]:
    lock = read_json(repo / "skills-lock.json").get("skills", {})
    entries = {name: lock.get(name, {}) for name in ("archify", "archify-pr")}
    refs = {name: entry.get("ref") for name, entry in entries.items()}
    commits = {name: entry.get("commit") for name, entry in entries.items()}
    versions = {copy: read_json(repo / copy / "skill-release.json").get("version") for copy in COPIES}
    workflow = repo / WORKFLOW
    pin = PIN.search(workflow.read_text(encoding="utf-8", errors="replace")) if workflow.is_file() else None
    installed_tag = refs.get("archify")
    problems = []
    if not any(entries.values()):
        status = "not_installed"
    else:
        if len(set(refs.values())) != 1 or not installed_tag or not STABLE_TAG.match(str(installed_tag)):
            problems.append("the core and pull request skills are not pinned to the same stable tag in skills-lock.json")
        if len(set(commits.values())) != 1:
            problems.append("the core and pull request skills come from different commits")
        present = {copy: v for copy, v in versions.items() if v}
        if not present:
            problems.append("no installed skill folder; restore from skills-lock.json")
        elif installed_tag and any(f"v{v}" != installed_tag for v in present.values()):
            problems.append("an installed skill folder does not match the version in skills-lock.json")
        if pin and installed_tag and pin.group(2) != installed_tag:
            problems.append("the upstream diff action pin names a different release than skills-lock.json")
        if pin and commits.get("archify") and pin.group(1) != commits.get("archify"):
            problems.append("the upstream diff action pin is not the commit of the installed release")
        if problems:
            status = "inconsistent"
        elif not latest_tag:
            status = "unknown_latest"
        elif key(latest_tag) > key(str(installed_tag)):
            status = "update_available"
        else:
            status = "current"
    return {
        "status": status,
        "installed": {"tag": installed_tag, "commit": commits.get("archify"), "skill_versions": versions},
        "latest": {"tag": latest_tag, "commit": latest_commit, **(channel or {})},
        "drift_guard": {"present": workflow.is_file(), "toolkit_sha": pin.group(1) if pin else None,
                        "toolkit_tag": pin.group(2) if pin else None},
        "problems": problems,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", default=".")
    parser.add_argument("--latest-tag")
    parser.add_argument("--latest-commit")
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve()
    if not repo.is_dir():
        print(json.dumps({"error": f"not a directory: {repo}"}))
        return 2
    if args.latest_tag:
        if not STABLE_TAG.match(args.latest_tag):
            print(json.dumps({"error": "--latest-tag must be a stable tag such as v3.4.0"}))
            return 2
        latest_tag, latest_commit, channel = args.latest_tag, args.latest_commit, {"source": "argument"}
    else:
        latest_tag, latest_commit, channel = latest_from_github()
    report = assess(repo, latest_tag, latest_commit, channel)
    print(json.dumps(report, indent=2))
    return 0 if report["status"] in ("current", "update_available") else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
