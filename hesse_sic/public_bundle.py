"""Stream the files named in PUBLIC_FILES.txt as a portable tar archive."""

from io import BytesIO
from pathlib import Path
import re
import sys
import tarfile


ROOT = Path(__file__).resolve().parent
INTERPRETER = re.compile(rb"""/(?:Users|home)/[^\s'"`]+/\.venv/bin/python""")
LOCAL_PATH = re.compile(rb"/(?:Users|home|private|tmp|var/folders|mnt/data)/")
EMAIL = re.compile(rb"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}")


def publication_files():
    files = {}
    for name in (ROOT / "PUBLIC_FILES.txt").read_text().splitlines():
        if not re.fullmatch(r"[A-Za-z0-9_]+\.(?:md|py|txt)", name) or name in files:
            raise ValueError(f"Invalid or duplicate publication filename: {name!r}")
        path = ROOT / name
        if path.is_symlink():
            raise ValueError(f"Publication file is a symlink: {name}")
        data = INTERPRETER.sub(b"python", path.read_bytes())
        if LOCAL_PATH.search(data) or (path.suffix == ".md" and EMAIL.search(data)):
            raise ValueError(f"Machine-specific path or contact address in {name}")
        files[name] = data
    return files


def main():
    files = publication_files()
    with tarfile.open(fileobj=sys.stdout.buffer, mode="w|") as archive:
        for name, data in files.items():
            member = tarfile.TarInfo(name)
            member.size = len(data)
            archive.addfile(member, BytesIO(data))


if __name__ == "__main__":
    main()
