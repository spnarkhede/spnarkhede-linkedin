"""Regenerate filestructure.txt: a tree of the tracked repo files."""

from __future__ import annotations

from common import ROOT, tracked_files

OUTPUT = ROOT / "filestructure.txt"


def build_tree(paths) -> dict:
    tree: dict = {}
    for path in paths:
        node = tree
        for part in path.relative_to(ROOT).parts:
            node = node.setdefault(part, {})
    return tree


def render(tree: dict, depth: int = 0) -> list[str]:
    lines = []
    for name in sorted(tree, key=str.lower):
        lines.append(f"{'    ' * depth}|-- {name}")
        lines.extend(render(tree[name], depth + 1))
    return lines


if __name__ == "__main__":
    files = [p for p in tracked_files() if p != OUTPUT]
    OUTPUT.write_text("\n".join(render(build_tree(files))) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")
