#!/usr/bin/env python3
"""Dependency-free quality checks for the Product Designer OS repository."""

from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []


def fail(message: str) -> None:
    ERRORS.append(message)


def tracked_files():
    result = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, text=True, capture_output=True, check=True
    )
    return {line.strip() for line in result.stdout.splitlines() if line.strip()}


def check_file_index():
    index_path = ROOT / "FILE-INDEX.md"
    content = index_path.read_text(encoding="utf-8")
    tick = chr(96)
    pattern = re.compile(r"^- " + re.escape(tick) + r"([^" + re.escape(tick) + r"]+)" + re.escape(tick) + r"$", re.MULTILINE)
    listed = set(pattern.findall(content))
    actual = tracked_files()
    for path in sorted(actual - listed):
        fail(f"FILE-INDEX.md is missing: {path}")
    for path in sorted(listed - actual):
        fail(f"FILE-INDEX.md lists a missing/untracked path: {path}")


def check_local_links():
    pattern = re.compile(r"!?\\[[^\\]]*\\]\\(([^)]+)\\)")
    for md_file in ROOT.rglob("*.md"):
        if ".git" in md_file.parts:
            continue
        text = md_file.read_text(encoding="utf-8")
        for raw_target in pattern.findall(text):
            target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("//") or not parsed.path:
                continue
            resolved = (md_file.parent / unquote(parsed.path)).resolve()
            if not resolved.exists():
                fail(f"{md_file.relative_to(ROOT)} has broken link: {target}")


def check_markdown_tables():
    for md_file in ROOT.rglob("*.md"):
        lines = md_file.read_text(encoding="utf-8").splitlines()
        for number, line in enumerate(lines[:-1], start=1):
            next_line = lines[number]
            if not (line.lstrip().startswith("|") and next_line.lstrip().startswith("|")):
                continue
            if not re.match(r"^\s*\|?\s*:?-{3,}", next_line):
                continue
            header_cells = len(line.strip().strip("|").split("|"))
            separator_cells = len(next_line.strip().strip("|").split("|"))
            if header_cells != separator_cells:
                fail(
                    f"{md_file.relative_to(ROOT)}:{number}: table has "
                    f"{header_cells} header columns but {separator_cells} separator columns"
                )


def check_skill_frontmatter():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
        return
    parts = skill.split("---", 2)
    if len(parts) < 3:
        fail("SKILL.md frontmatter is not closed")
        return
    frontmatter = parts[1]
    for key in ("name:", "description:"):
        if not re.search(rf"^\s*{re.escape(key)}\s*\S", frontmatter, re.MULTILINE):
            fail(f"SKILL.md frontmatter is missing a non-empty {key[:-1]}")


def check_workflow_sequence():
    for number in range(1, 11):
        matches = list((ROOT / "workflows").glob(f"{number:02d}-*.md"))
        if len(matches) != 1:
            fail(f"Expected exactly one workflow file for phase {number:02d}; found {len(matches)}")


def main():
    check_file_index()
    check_local_links()
    check_markdown_tables()
    check_skill_frontmatter()
    check_workflow_sequence()

    if ERRORS:
        print(f"Documentation validation failed: {len(ERRORS)} issue(s)")
        for error in ERRORS:
            print(f"- {error}")
        return 1

    print("Documentation validation passed.")
    print("- File index matches tracked repository files")
    print("- Local Markdown links resolve")
    print("- Markdown table column counts match")
    print("- SKILL.md frontmatter is present")
    print("- All ten workflow phases are present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
