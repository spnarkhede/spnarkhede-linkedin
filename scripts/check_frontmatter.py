"""Check that every SKILL.md parses with a strict YAML loader and follows the skill invariants.

Every plugin is checked. Skills that follow the repo convention (see Plugin.strict in common.py) must also have a
description of at most 400 characters with "Use when" and a "Not for X (use Y)" line, and no em dashes. Imported
skills only need valid frontmatter, a name equal to the folder name and a description under 1024 characters.
"""

from __future__ import annotations

import re

import yaml

from common import MAIN, PLUGINS, ROOT, load_json, main_guard, report, split_frontmatter

MAX_DESCRIPTION = 400
MAX_DESCRIPTION_IMPORTED = 1024
EM_DASH = "\u2014"
NOT_FOR_RE = re.compile(r"Not for [^.]*\(use [^)]+\)")


class UniqueKeyLoader(yaml.SafeLoader):
    """Safe loader that rejects duplicate mapping keys."""


def _construct_mapping(loader, node, deep=False):
    seen = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in seen:
            raise yaml.constructor.ConstructorError(None, None, f"duplicate key {key!r}", key_node.start_mark)
        seen.add(key)
    return yaml.SafeLoader.construct_mapping(loader, node, deep)


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)


def declared_count(plugin) -> int | None:
    match = re.match(r"(\d+)(?: LinkedIn)? skills", load_json(plugin.claude_plugin)["description"])
    return int(match.group(1)) if match else None


def check_skill(plugin, folder, errors: list[str]) -> None:
    skill_file = folder / "SKILL.md"
    rel = skill_file.relative_to(ROOT)
    if not skill_file.is_file():
        errors.append(f"{folder.relative_to(ROOT)}: missing SKILL.md")
        return
    text = skill_file.read_text(encoding="utf-8")
    try:
        raw, _ = split_frontmatter(text)
        meta = yaml.load(raw, Loader=UniqueKeyLoader)
    except (ValueError, yaml.YAMLError) as exc:
        errors.append(f"{rel}: {exc}")
        return
    if not isinstance(meta, dict):
        errors.append(f"{rel}: frontmatter is not a mapping")
        return
    if meta.get("name") != folder.name:
        errors.append(f"{rel}: name {meta.get('name')!r} does not match folder {folder.name!r}")
    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{rel}: description is missing")
        return
    if plugin.is_strict(folder.name):
        if len(description) > MAX_DESCRIPTION:
            errors.append(f"{rel}: description is {len(description)} characters, max {MAX_DESCRIPTION}")
        if "Use when" not in description:
            errors.append(f"{rel}: description must contain 'Use when'")
        if not NOT_FOR_RE.search(description):
            errors.append(f"{rel}: description must contain a 'Not for X (use Y)' line")
        if EM_DASH in text:
            errors.append(f"{rel}: contains an em dash")
    elif len(description) > MAX_DESCRIPTION_IMPORTED:
        errors.append(f"{rel}: description is {len(description)} characters, max {MAX_DESCRIPTION_IMPORTED}")


def run() -> int:
    errors: list[str] = []
    total = 0
    seen: dict[str, str] = {}
    for plugin in PLUGINS:
        dirs = plugin.skill_dirs()
        total += len(dirs)
        count = declared_count(plugin)
        if count is not None and count != len(dirs):
            errors.append(f"{plugin.name}: plugin.json declares {count} skills but {len(dirs)} folders exist")
        if plugin is MAIN and count is None:
            errors.append("plugin.json description must start with '<N> skills'")
        for folder in dirs:
            if folder.name in seen:
                errors.append(f"skill name {folder.name!r} exists in {seen[folder.name]} and {plugin.name}")
            seen[folder.name] = plugin.name
            check_skill(plugin, folder, errors)
    return report(errors, f"{total} skills in {len(PLUGINS)} plugins have valid frontmatter")


if __name__ == "__main__":
    main_guard(run)
