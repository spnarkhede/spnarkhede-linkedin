"""Fail when a relative Markdown link points at a file or folder that does not exist."""

from __future__ import annotations

import re
from urllib.parse import unquote

from common import ROOT, main_guard, report, tracked_files

LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|!\[[^\]]*\]\(([^)\s]+)\)")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "#", "tel:")


def links(text: str):
    in_fence = False
    for number, line in enumerate(text.splitlines(), start=1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in LINK_RE.finditer(line):
            yield number, match.group(1) or match.group(2)


def run() -> int:
    errors: list[str] = []
    files = [p for p in tracked_files() if p.suffix.lower() == ".md"]
    checked = 0
    for path in files:
        for number, target in links(path.read_text(encoding="utf-8")):
            if target.startswith(EXTERNAL_PREFIXES):
                continue
            checked += 1
            clean = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not clean:
                continue
            resolved = (ROOT / clean.lstrip("/")) if clean.startswith("/") else (path.parent / clean)
            if not resolved.exists():
                errors.append(f"{path.relative_to(ROOT)}:{number}: broken link {target}")
    return report(errors, f"{checked} relative links resolve in {len(files)} Markdown files")


if __name__ == "__main__":
    main_guard(run)
