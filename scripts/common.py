"""Shared paths and helpers for the repo check and sync scripts."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_NAME = "spnarkhede-linkedin"
PLUGIN_DIR = ROOT / "plugins" / PLUGIN_NAME
SKILLS_DIR = PLUGIN_DIR / "skills"

CLAUDE_PLUGIN = PLUGIN_DIR / ".claude-plugin" / "plugin.json"
CODEX_PLUGIN = PLUGIN_DIR / ".codex-plugin" / "plugin.json"
CLAUDE_MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
CODEX_MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
GEMINI_EXTENSION = ROOT / "gemini-extension.json"

# Directories that mirror plugins/spnarkhede-linkedin/skills. Never edit by hand.
MIRRORS = [
    ROOT / ".claude" / "skills",
    ROOT / ".github" / "skills",
    ROOT / "skills",
]
PROMPTS_DIR = ROOT / "docs" / "prompts"
LICENSE_PAGE = ROOT / "docs" / "license.html"
PLUGIN_ARCHIVE = ROOT / "docs" / "downloads" / f"{PLUGIN_NAME}.plugin"

# Second plugin: the guided audit meta skill with its 32 reference files.
AUTHORITY_NAME = "linkedin-authority-architect"
AUTHORITY_DIR = ROOT / "plugins" / AUTHORITY_NAME
AUTHORITY_SKILLS_DIR = AUTHORITY_DIR / "skills"
AUTHORITY_CLAUDE_PLUGIN = AUTHORITY_DIR / ".claude-plugin" / "plugin.json"
AUTHORITY_CODEX_PLUGIN = AUTHORITY_DIR / ".codex-plugin" / "plugin.json"
AUTHORITY_ARCHIVE = ROOT / "docs" / "downloads" / f"{AUTHORITY_NAME}.plugin"

# Every plugin folder with the archive built from it.
PLUGIN_BUILDS = [(PLUGIN_DIR, PLUGIN_ARCHIVE), (AUTHORITY_DIR, AUTHORITY_ARCHIVE)]

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", re.DOTALL)


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def skill_dirs() -> list[Path]:
    return sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())


def split_frontmatter(text: str) -> tuple[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("missing or unterminated YAML frontmatter")
    return match.group(1), match.group(2)


def tracked_files() -> list[Path]:
    """Files git tracks or would track (not ignored); falls back to a walk."""
    try:
        out = subprocess.run(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        return [ROOT / line for line in out.splitlines() if (ROOT / line).is_file()]
    except (OSError, subprocess.CalledProcessError):
        return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]


def report(errors: list[str], ok_message: str) -> int:
    if errors:
        for error in errors:
            print(f"FAIL {error}")
        return 1
    print(f"OK {ok_message}")
    return 0


def main_guard(func) -> None:
    sys.exit(func())
