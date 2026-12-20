#!/usr/bin/env python3
"""Write or check the diagram toolkit architecture diff workflow, with every action pinned to a full commit SHA.

The workflow comes from architecture-diff.workflow.yml in this folder. Pins are resolved with
`git ls-remote` (no API token): the diagram toolkit release tag you name, and the newest stable vX.Y.Z tag of
actions/checkout, actions/setup-node and actions/upload-artifact. --pins FILE skips the network and
reads the same values from JSON (used by tests and air-gapped runs).

Usage:
  python3 write_drift_guard.py --repo PATH --toolkit-tag vX.Y.Z [--language ts|py|java|kotlin] [--source-root DIR] [--pins FILE]
  python3 write_drift_guard.py --repo PATH --check
Writes .github/workflows/architecture-diff.yml and adds /.diagram-diff/ to .gitignore.
--check prints the pins found in the existing workflow and changes nothing.
Exit 0 on success, 1 when a pin cannot be resolved or --check finds no workflow, 2 on bad input.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess  # nosec B404 - fixed argument lists, no shell
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "architecture-diff.workflow.yml"
WORKFLOW = Path(".github/workflows/architecture-diff.yml")
ACTIONS = {"checkout": "actions/checkout", "setup_node": "actions/setup-node", "upload_artifact": "actions/upload-artifact"}
UPSTREAM_REPO = "tt-a1i/archify"
STABLE_TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")
SHA = re.compile(r"^[0-9a-f]{40}$")
ACTION_LANGUAGES = ("ts", "py", "java", "kotlin")
USES = re.compile(r"uses:\s*([\w.-]+/[\w./-]+)@([0-9a-f]{40})\s*#\s*(v\S+)")


def ls_remote(repo: str, options: tuple[str, ...] = (), patterns: tuple[str, ...] = ()) -> str:
    try:
        proc = subprocess.run(["git", "ls-remote", *options, f"https://github.com/{repo}", *patterns],  # nosec B603
                              capture_output=True, text=True, timeout=90)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return proc.stdout if proc.returncode == 0 else ""


def newest_stable(output: str) -> str | None:
    tags = {line.split("refs/tags/")[-1].strip() for line in output.splitlines()}
    stable = [t for t in tags if STABLE_TAG.match(t)]
    return max(stable, key=lambda t: tuple(int(x) for x in STABLE_TAG.match(t).groups()), default=None)  # type: ignore[union-attr]


def tag_commit(repo: str, tag: str) -> str | None:
    peeled = ls_remote(repo, patterns=(f"refs/tags/{tag}^{{}}",)).split()
    if peeled:
        return peeled[0]
    plain = ls_remote(repo, patterns=(f"refs/tags/{tag}",)).split()
    return plain[0] if plain else None


def resolve_pins(toolkit_tag: str) -> dict[str, dict[str, str | None]]:
    pins: dict[str, dict[str, str | None]] = {"toolkit": {"tag": toolkit_tag, "sha": tag_commit(UPSTREAM_REPO, toolkit_tag)}}
    for key, repo in ACTIONS.items():
        tag = newest_stable(ls_remote(repo, options=("--tags", "--refs")))
        pins[key] = {"tag": tag, "sha": tag_commit(repo, tag) if tag else None}
    return pins


def render(pins: dict[str, dict[str, str | None]], language: str | None, source_root: str) -> str:
    text = TEMPLATE.read_text(encoding="utf-8")
    for key in ("toolkit", *ACTIONS):
        text = text.replace(f"@@{key.upper()}_SHA@@", str(pins[key]["sha"]))
        text = text.replace(f"@@{key.upper()}_TAG@@", str(pins[key]["tag"]))
    if language:
        analysis = f"          analysis-path: {source_root}\n          language: {language}\n"
    else:
        analysis = ""
    return text.replace("@@ANALYSIS@@\n", analysis)


def ensure_gitignore(repo: Path) -> bool:
    path = repo / ".gitignore"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    if "/.diagram-diff/" in text.splitlines():
        return False
    prefix = "" if not text or text.endswith("\n") else "\n"
    path.write_text(text + prefix + "# the upstream diff action report output\n/.diagram-diff/\n", encoding="utf-8")
    return True


def check(repo: Path) -> int:
    path = repo / WORKFLOW
    if not path.is_file():
        print(json.dumps({"present": False}))
        return 1
    found = {repo_name: {"sha": sha, "tag": tag} for repo_name, sha, tag in USES.findall(path.read_text(encoding="utf-8"))}
    unpinned = [m for m in re.findall(r"uses:\s*(\S+)", path.read_text(encoding="utf-8"))
                if not re.search(r"@[0-9a-f]{40}$", m)]
    print(json.dumps({"present": True, "pins": found, "unpinned": unpinned}, indent=2))
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", default=".")
    parser.add_argument("--toolkit-tag")
    parser.add_argument("--language", choices=ACTION_LANGUAGES)
    parser.add_argument("--source-root", default=".")
    parser.add_argument("--pins", help="JSON file with the pins, instead of resolving them over the network")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve()
    if not repo.is_dir():
        print(json.dumps({"error": f"not a directory: {repo}"}))
        return 2
    if args.check:
        return check(repo)
    if not args.toolkit_tag or not STABLE_TAG.match(args.toolkit_tag):
        print(json.dumps({"error": "--toolkit-tag must be a stable tag such as v3.4.0"}))
        return 2
    if re.search(r"[^\w./-]", args.source_root) or args.source_root.startswith(("/", "..")):
        print(json.dumps({"error": "--source-root must be a relative path inside the repository"}))
        return 2
    if args.pins:
        pins = json.loads(Path(args.pins).read_text(encoding="utf-8"))
        pins["toolkit"] = {"tag": args.toolkit_tag, "sha": pins.get("toolkit", {}).get("sha")}
    else:
        pins = resolve_pins(args.toolkit_tag)
    missing = [k for k in ("toolkit", *ACTIONS) if not pins.get(k, {}).get("sha") or not SHA.match(str(pins[k]["sha"]))
               or not pins[k].get("tag")]
    if missing:
        print(json.dumps({"written": False, "unresolved": missing}))
        return 1
    target = repo / WORKFLOW
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(pins, args.language, args.source_root), encoding="utf-8", newline="\n")
    print(json.dumps({"written": True, "workflow": WORKFLOW.as_posix(), "pins": pins,
                      "code_analysis": args.language, "gitignore_updated": ensure_gitignore(repo)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
