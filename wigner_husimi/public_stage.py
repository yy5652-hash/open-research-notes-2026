"""Validate or stage the manifest without changing the archived sources."""

import argparse
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
MANIFEST = "PUBLIC_FILES.txt"
OUTPUT = ROOT / "public_stage"
LOCAL_PYTHON = re.compile(r"/Users/[^\s'\"<>]+/\.venv/bin/python")
LOCAL_PATH = re.compile(r"(?<![A-Za-z0-9/])(?:~|)/(?:Users|private|tmp|var|home)(?:/|\b)")
EMAIL = re.compile(r"[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}")
STATUS_LINK = re.compile(r"\[([^\]]+)\]\(STATUS\.md(?:#[^)]*)?\)")
LOCAL_LINK = re.compile(r"\]\(([\w.-]+\.(?:md|py|cpp|txt))(?:#[^)]*)?\)")


def staged_text(name, content):
    if name == "public_stage.py":
        return content
    if name.endswith(".md"):
        content = STATUS_LINK.sub(r"\1 (archived status)", content)
        content = re.sub(r"\[([^\]]+)\]\(" + LOCAL_PYTHON.pattern + r"\)", r"\1", content)
        content = LOCAL_PYTHON.sub("python", content)
        content = content.replace("/private/tmp", "a temporary build directory")
        if EMAIL.search(content):
            raise ValueError(f"Email-like text in {name}")
    if LOCAL_PATH.search(content):
        raise ValueError(f"Machine-local path in {name}")
    return content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate without writing files")
    args = parser.parse_args()
    names = (ROOT / MANIFEST).read_text(encoding="utf-8").splitlines()
    if len(names) != len(set(names)) or {"PUBLIC_NOTE.md", MANIFEST} - set(names):
        raise ValueError("Incomplete manifest or duplicate entries")
    for name in names:
        path = ROOT / name
        if not re.fullmatch(r"[A-Za-z0-9_]+\.(md|py|cpp|txt)", name) or path.is_symlink():
            raise ValueError(f"Invalid manifest entry {name!r}")
        if name.endswith(".txt") and name != MANIFEST:
            raise ValueError(f"Unexpected text file {name!r}")
    files = {
        name: staged_text(name, (ROOT / name).read_text(encoding="utf-8"))
        for name in names
    }
    for name, content in files.items():
        if name.endswith(".md"):
            missing = set(LOCAL_LINK.findall(content)) - files.keys()
            if missing:
                raise ValueError(f"Missing local links in {name}: {sorted(missing)}")
    if not args.check:
        OUTPUT.mkdir()
        for name, content in files.items():
            (OUTPUT / name).write_text(content, encoding="utf-8")
    print(f"Validated {len(files)} publication files.")


if __name__ == "__main__":
    main()
