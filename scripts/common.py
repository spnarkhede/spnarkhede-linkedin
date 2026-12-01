"""Shared paths and helpers for the repo check and sync scripts."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Plugin:
    """One independent plugin under plugins/<name>/.

    mirror: copy its skills into .claude/skills, .github/skills, skills/ and docs/prompts.
    strict: regex of skill names that must follow the repo skill invariants (Use when, Not for, length,
            no em dashes). None means imported skills that only need valid frontmatter.
    """

    name: str
    mirror: bool = False
    strict: str | None = r".*"

    @property
    def dir(self) -> Path:
        return ROOT / "plugins" / self.name

    @property
    def skills_dir(self) -> Path:
        return self.dir / "skills"

    @property
    def claude_plugin(self) -> Path:
        return self.dir / ".claude-plugin" / "plugin.json"

    @property
    def codex_plugin(self) -> Path:
        return self.dir / ".codex-plugin" / "plugin.json"

    @property
    def archive(self) -> Path:
        return ROOT / "docs" / "downloads" / f"{self.name}.plugin"

    def skill_dirs(self) -> list[Path]:
        return sorted(p for p in self.skills_dir.iterdir() if p.is_dir())

    def is_strict(self, skill_name: str) -> bool:
        return self.strict is not None and re.fullmatch(self.strict, skill_name) is not None


PLUGINS = [
    Plugin("spnarkhede-linkedin", mirror=True, strict=r".*"),
    Plugin("spnarkhede-linkedin-architect", mirror=False, strict=r".*"),
    Plugin("spnarkhede-linkedin-master", mirror=False, strict=None),
    Plugin("spnarkhede-linkedin-sections", mirror=True, strict=r"section-.*"),
]
MAIN = PLUGINS[0]
ARCHITECT = PLUGINS[1]

# Names used by the scripts that only deal with the main plugin.
PLUGIN_NAME = MAIN.name
PLUGIN_DIR = MAIN.dir
SKILLS_DIR = MAIN.skills_dir
CLAUDE_PLUGIN = MAIN.claude_plugin
CODEX_PLUGIN = MAIN.codex_plugin

CLAUDE_MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
CODEX_MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
GEMINI_EXTENSION = ROOT / "gemini-extension.json"

# Directories that mirror the skills of every plugin with mirror=True. Never edit by hand.
MIRRORS = [
    ROOT / ".claude" / "skills",
    ROOT / ".github" / "skills",
    ROOT / "skills",
]
PROMPTS_DIR = ROOT / "docs" / "prompts"
LICENSE_PAGE = ROOT / "docs" / "license.html"
CATALOG = ROOT / "docs" / "assets" / "catalog.json"

# Every plugin folder with the archive built from it.
PLUGIN_BUILDS = [(p.dir, p.archive) for p in PLUGINS]

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", re.DOTALL)


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def skill_dirs() -> list[Path]:
    return MAIN.skill_dirs()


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
