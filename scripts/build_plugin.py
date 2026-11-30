"""Build docs/downloads/spnarkhede-linkedin.plugin from the plugin folder.

The archive is deterministic (fixed timestamps, sorted entries, LF line endings in text files),
so rebuilding without changes produces identical bytes.

Usage:
  python scripts/build_plugin.py          rebuild the archive
  python scripts/build_plugin.py --check  fail if the archive is out of date
"""

from __future__ import annotations

import argparse
import io
import sys
import zipfile

from common import PLUGIN_ARCHIVE, PLUGIN_DIR, ROOT

TEXT_SUFFIXES = {".md", ".json", ".txt"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def archive_entries() -> dict:
    entries = {}
    for path in sorted(p for p in PLUGIN_DIR.rglob("*") if p.is_file()):
        data = path.read_bytes()
        if path.suffix.lower() in TEXT_SUFFIXES or path.name in {"LICENSE", "NOTICE"}:
            data = data.replace(b"\r\n", b"\n")
        entries[path.relative_to(PLUGIN_DIR).as_posix()] = data
    return entries


def build_bytes(entries: dict) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in entries.items():
            info = zipfile.ZipInfo(name, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, data)
    return buffer.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="fail instead of writing")
    args = parser.parse_args()

    entries = archive_entries()
    if args.check:
        if not PLUGIN_ARCHIVE.is_file():
            print(f"FAIL missing {PLUGIN_ARCHIVE.relative_to(ROOT)}")
            return 1
        with zipfile.ZipFile(PLUGIN_ARCHIVE) as archive:
            actual = {n: archive.read(n).replace(b"\r\n", b"\n") for n in archive.namelist() if not n.endswith("/")}
        expected = {n: d.replace(b"\r\n", b"\n") for n, d in entries.items()}
        problems = [f"missing from archive: {n}" for n in sorted(expected.keys() - actual.keys())]
        problems += [f"unexpected in archive: {n}" for n in sorted(actual.keys() - expected.keys())]
        problems += [f"differs from source: {n}" for n in sorted(expected.keys() & actual.keys()) if expected[n] != actual[n]]
        for problem in problems:
            print(f"FAIL {problem}")
        if problems:
            print("Run: python scripts/build_plugin.py")
            return 1
        print(f"OK {PLUGIN_ARCHIVE.relative_to(ROOT)} matches the plugin folder ({len(expected)} files)")
        return 0

    PLUGIN_ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    PLUGIN_ARCHIVE.write_bytes(build_bytes(entries))
    print(f"Built {PLUGIN_ARCHIVE.relative_to(ROOT)} with {len(entries)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
