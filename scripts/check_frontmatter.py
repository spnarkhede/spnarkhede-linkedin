"""Check that every SKILL.md parses with a strict YAML loader and follows the skill invariants."""

from __future__ import annotations

import re

import yaml

from common import AUTHORITY_SKILLS_DIR, CLAUDE_PLUGIN, ROOT, SKILLS_DIR, load_json, main_guard, report, skill_dirs, split_frontmatter

MAX_DESCRIPTION = 400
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


def declared_count() -> int | None:
    match = re.match(r"(\d+) skills", load_json(CLAUDE_PLUGIN)["description"])
    return int(match.group(1)) if match else None


def run() -> int:
    errors: list[str] = []
    dirs = skill_dirs()
    count = declared_count()
    if count is None:
        errors.append("plugin.json description must start with '<N> skills'")
    elif count != len(dirs):
        errors.append(f"plugin.json declares {count} skills but {len(dirs)} folders exist")

    for folder in [*dirs, *sorted(p for p in AUTHORITY_SKILLS_DIR.iterdir() if p.is_dir())]:
        skill_file = folder / "SKILL.md"
        rel = skill_file.relative_to(ROOT)
        if not skill_file.is_file():
            errors.append(f"{folder.relative_to(ROOT)}: missing SKILL.md")
            continue
        text = skill_file.read_text(encoding="utf-8")
        try:
            raw, _ = split_frontmatter(text)
            meta = yaml.load(raw, Loader=UniqueKeyLoader)
        except (ValueError, yaml.YAMLError) as exc:
            errors.append(f"{rel}: {exc}")
            continue
        if not isinstance(meta, dict):
            errors.append(f"{rel}: frontmatter is not a mapping")
            continue
        if meta.get("name") != folder.name:
            errors.append(f"{rel}: name {meta.get('name')!r} does not match folder {folder.name!r}")
        description = meta.get("description")
        if not isinstance(description, str) or not description.strip():
            errors.append(f"{rel}: description is missing")
            continue
        if len(description) > MAX_DESCRIPTION:
            errors.append(f"{rel}: description is {len(description)} characters, max {MAX_DESCRIPTION}")
        if "Use when" not in description:
            errors.append(f"{rel}: description must contain 'Use when'")
        if not NOT_FOR_RE.search(description):
            errors.append(f"{rel}: description must contain a 'Not for X (use Y)' line")
        if EM_DASH in text:
            errors.append(f"{rel}: contains an em dash")

    return report(errors, f"{len(dirs)} skills in {SKILLS_DIR.relative_to(ROOT)} and the authority skill have valid frontmatter")


if __name__ == "__main__":
    main_guard(run)
