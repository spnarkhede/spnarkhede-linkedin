"""Fail when a plugin's manifests disagree, or when derived mirrors, catalog and archives drift from the skills."""

from __future__ import annotations

import json
import re
import subprocess
import sys

from common import (
    ARCHITECT,
    CLAUDE_MARKETPLACE,
    CODEX_MARKETPLACE,
    GEMINI_EXTENSION,
    MAIN,
    PLUGINS,
    ROOT,
    load_json,
    main_guard,
    report,
)

SHARED_FIELDS = ("name", "version", "description", "author", "repository", "homepage", "license")


def marketplace_entry(data: dict, label: str, errors: list[str], name: str) -> dict:
    entries = [p for p in data.get("plugins", []) if p.get("name") == name]
    if len(entries) != 1:
        errors.append(f"{label}: expected exactly one plugin named {name}, found {len(entries)}")
        return {}
    return entries[0]


def check_shared(sources: dict, errors: list[str]) -> None:
    for field in SHARED_FIELDS:
        values = {label: json.dumps(data[field], sort_keys=True) for label, data in sources.items() if field in data}
        if len(set(values.values())) > 1:
            detail = "; ".join(f"{label}={value}" for label, value in values.items())
            errors.append(f"field {field!r} differs: {detail}")


def check_plugin(plugin, errors: list[str]) -> None:
    """Each plugin is independent: its own manifests, icon, license and skills, with no shared version."""
    claude = load_json(plugin.claude_plugin)
    codex = load_json(plugin.codex_plugin)
    claude_entry = marketplace_entry(load_json(CLAUDE_MARKETPLACE), ".claude-plugin/marketplace.json", errors, plugin.name)
    codex_entry = marketplace_entry(load_json(CODEX_MARKETPLACE), ".agents/plugins/marketplace.json", errors, plugin.name)
    sources = {
        f"{plugin.name} claude plugin.json": claude,
        f"{plugin.name} codex plugin.json": codex,
        f"{plugin.name} claude marketplace entry": claude_entry,
        f"{plugin.name} codex marketplace entry": codex_entry,
    }
    if plugin is MAIN and GEMINI_EXTENSION.is_file():
        sources["gemini-extension.json"] = load_json(GEMINI_EXTENSION)
    check_shared(sources, errors)

    dirs = plugin.skill_dirs()
    for label, text in (("description", claude.get("description", "")), ("codex longDescription", codex.get("interface", {}).get("longDescription", ""))):
        found = re.match(r"(\d+)(?: LinkedIn)? skills", text)
        if found and int(found.group(1)) != len(dirs):
            errors.append(f"{plugin.name}: {label} says {found.group(1)} skills but {len(dirs)} skill folders exist")

    icon = plugin.codex_plugin.parent.parent / codex["interface"]["composerIcon"]
    if not icon.is_file():
        errors.append(f"{plugin.name}: composerIcon missing: {icon.relative_to(ROOT)}")
    if not (plugin.codex_plugin.parent.parent / codex["skills"]).is_dir():
        errors.append(f"{plugin.name}: codex skills path missing")
    for name in ("LICENSE", "NOTICE", "README.md"):
        if not (plugin.dir / name).is_file():
            errors.append(f"{plugin.name}: missing {name}")


def check_architect(errors: list[str]) -> None:
    skill_dir = ARCHITECT.skills_dir / ARCHITECT.name
    if not (skill_dir / "SKILL.md").is_file():
        errors.append(f"missing {(skill_dir / 'SKILL.md').relative_to(ROOT)}")
    references = skill_dir / "references"
    count = len([p for p in references.rglob("*") if p.is_file()]) if references.is_dir() else 0
    if count != 32:
        errors.append(f"{references.relative_to(ROOT)} must hold the 32 reference files, found {count}")
    if not list((ARCHITECT.dir / "commands").glob("*.md")):
        errors.append(f"{ARCHITECT.name}/commands has no slash commands")


def run() -> int:
    errors: list[str] = []
    for plugin in PLUGINS:
        check_plugin(plugin, errors)
    check_architect(errors)

    main_version = load_json(MAIN.claude_plugin).get("version")
    marketplace_version = load_json(CLAUDE_MARKETPLACE).get("metadata", {}).get("version")
    if marketplace_version != main_version:
        errors.append(f"marketplace metadata.version {marketplace_version!r} != {MAIN.name} version {main_version!r}")
    if load_json(CLAUDE_MARKETPLACE).get("name") != load_json(CODEX_MARKETPLACE).get("name"):
        errors.append("marketplace names differ between Claude and Codex")
    listed = {p["name"] for p in load_json(CLAUDE_MARKETPLACE).get("plugins", [])}
    if listed != {p.name for p in PLUGINS}:
        errors.append(f"marketplace lists {sorted(listed)} but plugins/ has {sorted(p.name for p in PLUGINS)}")

    agents = (ROOT / "AGENTS.md").read_bytes().replace(b"\r\n", b"\n")
    if agents != (ROOT / "CLAUDE.md").read_bytes().replace(b"\r\n", b"\n"):
        errors.append("AGENTS.md and CLAUDE.md must be identical")

    for script in ("sync_mirrors.py", "build_plugin.py"):
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / script), "--check"], capture_output=True, text=True)
        if result.returncode != 0:
            errors.extend(line for line in result.stdout.splitlines() if line.startswith("FAIL") or line.startswith("Run:"))

    return report(errors, f"{len(PLUGINS)} independent plugins have matching manifests; mirrors, catalog and archives are current")


if __name__ == "__main__":
    main_guard(run)
