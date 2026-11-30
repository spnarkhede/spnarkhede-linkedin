"""Fail when the platform manifests disagree, or when derived mirrors drift from the skills."""

from __future__ import annotations

import json
import re
import subprocess
import sys

from common import (
    CLAUDE_MARKETPLACE,
    CLAUDE_PLUGIN,
    CODEX_MARKETPLACE,
    CODEX_PLUGIN,
    GEMINI_EXTENSION,
    PLUGIN_NAME,
    ROOT,
    load_json,
    main_guard,
    report,
    skill_dirs,
)

SHARED_FIELDS = ("name", "version", "description", "author", "repository", "homepage", "license")


def marketplace_entry(data: dict, label: str, errors: list[str]) -> dict:
    entries = [p for p in data.get("plugins", []) if p.get("name") == PLUGIN_NAME]
    if len(entries) != 1:
        errors.append(f"{label}: expected exactly one plugin named {PLUGIN_NAME}, found {len(entries)}")
        return {}
    return entries[0]


def run() -> int:
    errors: list[str] = []
    claude_plugin = load_json(CLAUDE_PLUGIN)
    codex_plugin = load_json(CODEX_PLUGIN)
    claude_entry = marketplace_entry(load_json(CLAUDE_MARKETPLACE), ".claude-plugin/marketplace.json", errors)
    codex_entry = marketplace_entry(load_json(CODEX_MARKETPLACE), ".agents/plugins/marketplace.json", errors)

    sources = {
        "claude plugin.json": claude_plugin,
        "codex plugin.json": codex_plugin,
        "claude marketplace entry": claude_entry,
        "codex marketplace entry": codex_entry,
    }
    if GEMINI_EXTENSION.is_file():
        sources["gemini-extension.json"] = load_json(GEMINI_EXTENSION)

    for field in SHARED_FIELDS:
        values = {label: json.dumps(data[field], sort_keys=True) for label, data in sources.items() if field in data}
        if len(set(values.values())) > 1:
            detail = "; ".join(f"{label}={value}" for label, value in values.items())
            errors.append(f"field {field!r} differs: {detail}")

    marketplace_version = load_json(CLAUDE_MARKETPLACE).get("metadata", {}).get("version")
    if marketplace_version != claude_plugin.get("version"):
        errors.append(f"marketplace metadata.version {marketplace_version!r} != plugin version {claude_plugin.get('version')!r}")

    if load_json(CLAUDE_MARKETPLACE).get("name") != load_json(CODEX_MARKETPLACE).get("name"):
        errors.append("marketplace names differ between Claude and Codex")

    count = len(skill_dirs())
    match = re.match(r"(\d+) skills", claude_plugin.get("description", ""))
    if not match or int(match.group(1)) != count:
        errors.append(f"description skill count does not match {count} skill folders")
    for label, data in (("codex longDescription", codex_plugin.get("interface", {}).get("longDescription", "")),):
        found = re.match(r"(\d+) skills", data)
        if found and int(found.group(1)) != count:
            errors.append(f"{label} skill count does not match {count} skill folders")

    icon = CODEX_PLUGIN.parent.parent / codex_plugin["interface"]["composerIcon"]
    if not icon.is_file():
        errors.append(f"codex composerIcon missing: {icon.relative_to(ROOT)}")
    skills_path = CODEX_PLUGIN.parent.parent / codex_plugin["skills"]
    if not skills_path.is_dir():
        errors.append(f"codex skills path missing: {skills_path.relative_to(ROOT)}")

    agents = (ROOT / "AGENTS.md").read_bytes().replace(b"\r\n", b"\n")
    if agents != (ROOT / "CLAUDE.md").read_bytes().replace(b"\r\n", b"\n"):
        errors.append("AGENTS.md and CLAUDE.md must be identical")

    for script in ("sync_mirrors.py", "build_plugin.py"):
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / script), "--check"], capture_output=True, text=True)
        if result.returncode != 0:
            errors.extend(line for line in result.stdout.splitlines() if line.startswith("FAIL") or line.startswith("Run:"))

    return report(errors, f"manifests agree on version {claude_plugin.get('version')} and {count} skills; mirrors and archive are current")


if __name__ == "__main__":
    main_guard(run)
