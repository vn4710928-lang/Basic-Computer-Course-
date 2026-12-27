#!/usr/bin/env python3
"""Check that local Markdown links point to files or directories in this repository."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
errors = []
checked = 0

for markdown in ROOT.rglob("*.md"):
    if any(part in {".git", "node_modules"} for part in markdown.parts):
        continue
    text = markdown.read_text(encoding="utf-8")
    for raw in LINK_RE.findall(text):
        target = raw.strip().split(maxsplit=1)[0].strip("<>")
        parsed = urlsplit(target)
        if parsed.scheme or target.startswith("//") or not parsed.path:
            continue
        local = unquote(parsed.path)
        candidate = (markdown.parent / local).resolve()
        try:
            candidate.relative_to(ROOT)
        except ValueError:
            errors.append(f"{markdown.relative_to(ROOT)}: link escapes repository: {target}")
            continue
        checked += 1
        if not candidate.exists():
            errors.append(f"{markdown.relative_to(ROOT)}: missing target: {target}")

if errors:
    print("\n".join(errors))
    print(f"FAILED: {len(errors)} broken local link(s); checked {checked}.")
    sys.exit(1)

print(f"PASS: checked {checked} local Markdown link(s).")
