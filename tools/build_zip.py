#!/usr/bin/env python3
"""Build ashkenazi-genealogy.zip, the file people upload to the Claude app.

The archive holds the skill folder at its root, without the tests. It is
byte-for-byte reproducible, so `--check` can tell whether it is up to date.
"""

import io
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "ashkenazi-genealogy"
TARGET = ROOT / "ashkenazi-genealogy.zip"


def build() -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for path in sorted(SKILL.rglob("*")):
            inside = path.relative_to(SKILL)
            if not path.is_file() or inside.parts[0] == "tests":
                continue
            if "__pycache__" in inside.parts or path.name == ".DS_Store":
                continue
            info = zipfile.ZipInfo(f"{SKILL.name}/{inside.as_posix()}", (2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    return buffer.getvalue()


def main() -> int:
    data = build()
    if "--check" in sys.argv:
        if not TARGET.exists() or TARGET.read_bytes() != data:
            print("ashkenazi-genealogy.zip is out of date: run python3 tools/build_zip.py")
            return 1
        print("OK: the zip matches the skill folder.")
        return 0
    TARGET.write_bytes(data)
    print(f"Wrote {TARGET.name}, {len(data) // 1024} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
