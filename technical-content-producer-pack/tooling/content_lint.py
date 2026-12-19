"""Local checks for the Technical Content Producer pack: a workspace preflight and a draft lint.

Neither command reads the network or runs anything named in a file. Findings name a rule and a line number; the
preflight lists only counts and the names of the pack's own working files, so nothing inside a draft or a sample
can become an instruction to the agent.

Usage: python tooling/content_lint.py preflight --root <content workspace>
       python tooling/content_lint.py lint --draft <draft.md> [--root <content workspace>]
       python tooling/content_lint.py completion --report <completion.json>
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works under python -I, which leaves the script folder off the path
from completion_contract import validate_completion  # noqa: E402

STUDIO = ".content-studio"
WORKING_FILES = ["voice-profile.md", "publication-profile.md", "workboard.md"]
MAX_BYTES = 1_000_000
LONG_DASHES = re.compile("[\u2013\u2014]")
# Template placeholders such as <author's name>, <YYYY-MM-DD> or <one | two>. HTML and site module tags carry an
# attribute (=) or end in />, so they are not matched.
PLACEHOLDER = re.compile(r"<(?![/!\s])[^<>=\"\n]*(?:\s|\||\.\.\.|YYYY)[^<>=\"\n]*(?<![/\s])>|\bTODO\b|\bTBD\b|lorem ipsum")
# A short built-in list of tells; the full catalog is part of the editorial-quality-gate skill.
TELLS = ["delve", "tapestry", "in today's fast-paced world", "ever-evolving landscape", "let's dive in",
         "it's important to note", "it is important to note", "game-changer", "unlock the power", "harness the power",
         "in conclusion", "seamless", "supercharge"]


def read_text(path: Path) -> str:
    if not path.is_file() or path.stat().st_size > MAX_BYTES:
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def split_front_matter(text: str) -> tuple[str, str]:
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", text, re.S)
    return (match.group(1), match.group(2)) if match else ("", text)


def profile_rules(profile: str) -> dict[str, object]:
    """Read the limits and lists a publication profile written from the pack's template declares."""
    rules: dict[str, object] = {"banned": [], "min_words": 0, "min_headings": 0, "no_long_dashes": False,
                                "closing": ""}
    if m := re.search(r"^- Banned phrases:\s*(.+)$", profile, re.M | re.I):
        rules["banned"] = [p.strip().strip("\"'").lower() for p in re.split(r"[;,]", m.group(1))
                           if p.strip() and not p.strip().startswith("<")]
    if m := re.search(r"Minimum words:\s*(\d+)", profile, re.I):
        rules["min_words"] = int(m.group(1))
    if m := re.search(r"minimum headings:\s*(\d+)", profile, re.I):
        rules["min_headings"] = int(m.group(1))
    if m := re.search(r"^- Punctuation and casing:\s*(.+)$", profile, re.M | re.I):
        rules["no_long_dashes"] = bool(re.search(r"no (long|em|en)[ -]?dash", m.group(1), re.I))
    if m := re.search(r"^- Required closing section:\s*(.+)$", profile, re.M | re.I):
        value = m.group(1).strip()
        rules["closing"] = "" if value.startswith("<") else value.strip("`\"'")
    return rules


def lint(draft: Path, root: Path | None) -> dict[str, object]:
    text = read_text(draft)
    if not text:
        return {"valid": False, "errors": [{"rule": "draft_unreadable", "line": 0}], "warnings": []}
    front, body = split_front_matter(text)
    errors: list[dict[str, object]] = []
    warnings: list[dict[str, object]] = []
    offset = text[: len(text) - len(body)].count("\n")
    lines = body.splitlines()
    in_code = False
    prose: list[tuple[int, str]] = []
    for number, line in enumerate(lines, start=offset + 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if not in_code:
            prose.append((number, line))
    if not front:
        errors.append({"rule": "front_matter_missing", "line": 1})
    elif not re.search(r"^title:[ \t]*\S", front, re.M):
        errors.append({"rule": "front_matter_title_missing", "line": 1})
    words = sum(len(re.findall(r"[A-Za-z0-9][\w'-]*", line)) for _, line in prose)
    headings = sum(1 for _, line in prose if re.match(r"^#{2,4}\s+\S", line))
    for number, line in enumerate(front.splitlines(), start=2):
        if PLACEHOLDER.search(line):
            errors.append({"rule": "placeholder_left", "line": number})
    for number, line in prose:
        lowered = line.lower()
        if PLACEHOLDER.search(line):
            errors.append({"rule": "placeholder_left", "line": number})
        for tell in TELLS:
            if tell in lowered:
                warnings.append({"rule": f"machine_tell:{tell}", "line": number})
    root = root or Path.cwd()  # the content workspace, as for preflight and the hook wrappers
    profile = read_text(root / STUDIO / "publication-profile.md")
    rules = profile_rules(profile) if profile else {}
    if rules:
        for number, line in prose:
            lowered = line.lower()
            for phrase in rules["banned"]:  # type: ignore[union-attr]
                if phrase and phrase in lowered:
                    errors.append({"rule": f"banned_phrase:{phrase}", "line": number})
            if rules["no_long_dashes"] and LONG_DASHES.search(line):
                errors.append({"rule": "long_dash", "line": number})
        if words < int(rules["min_words"]):  # type: ignore[arg-type]
            errors.append({"rule": f"under_min_words:{words}<{rules['min_words']}", "line": 0})
        if headings < int(rules["min_headings"]):  # type: ignore[arg-type]
            errors.append({"rule": f"under_min_headings:{headings}<{rules['min_headings']}", "line": 0})
        closing = str(rules["closing"])
        normalized = " ".join(closing.split()).lower()
        if closing and not any(" ".join(line.split()).lower() == normalized for _, line in prose):
            errors.append({"rule": "closing_section_missing", "line": 0})
    else:
        warnings.append({"rule": "publication_profile_missing", "line": 0})
    ledger = root / STUDIO / "ledgers" / f"{draft.stem}.md"
    ledger_text = read_text(ledger)
    if not ledger_text:
        errors.append({"rule": "ledger_missing", "line": 0})
    elif re.search(r"\|\s*unverified\s*\|", ledger_text, re.I):
        warnings.append({"rule": "ledger_has_unverified_claims", "line": 0})
    return {"valid": not errors, "words": words, "headings": headings, "errors": errors, "warnings": warnings}


def preflight(root: Path) -> dict[str, object]:
    studio = root / STUDIO
    present = {name: (studio / name).is_file() for name in WORKING_FILES}
    count = lambda folder: len(list((studio / folder).glob("*.md"))) if (studio / folder).is_dir() else 0
    return {"content_studio": studio.is_dir(), "files": present, "ledgers": count("ledgers"),
            "reviews": count("reviews"),
            "missing": [name for name, ok in present.items() if not ok]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    pre = sub.add_parser("preflight")
    pre.add_argument("--root", default=".")
    lin = sub.add_parser("lint")
    lin.add_argument("--draft", required=True)
    lin.add_argument("--root")
    com = sub.add_parser("completion")
    com.add_argument("--report", required=True)
    args = parser.parse_args()
    if args.command == "preflight":
        print(json.dumps(preflight(Path(args.root).resolve()), indent=2))
        return 0
    if args.command == "lint":
        result = lint(Path(args.draft).resolve(), Path(args.root).resolve() if args.root else None)
        print(json.dumps(result, indent=2))
        return 0 if result["valid"] else 1
    try:
        report = json.loads(read_text(Path(args.report)) or "null")
    except json.JSONDecodeError:
        report = None
    errors = validate_completion(report)
    print(json.dumps({"valid": not errors, "errors": errors}))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
