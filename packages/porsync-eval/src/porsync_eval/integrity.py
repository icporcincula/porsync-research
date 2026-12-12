"""Hash selected files without modifying a release."""

import hashlib
import json
from pathlib import Path


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def make_manifest(root, paths, *, metadata=None):
    """Build a FILES or MANIFEST document from explicit relative paths."""
    root = Path(root).resolve()
    files = []
    seen = set()
    for name in paths:
        relative = Path(name)
        path = (root / relative).resolve()
        if relative.anchor or ".." in relative.parts or not path.is_relative_to(root):
            raise ValueError(f"invalid release path: {name}")
        if path in seen:
            raise ValueError(f"duplicate release path: {name}")
        seen.add(path)
        files.append({"path": relative.as_posix(), "sha256": sha256(path)})
    return {**(metadata or {}), "files": files}


def check_manifest(path):
    """Verify listed files relative to the JSON file. Raise on any mismatch."""
    path = Path(path)
    entries = json.loads(path.read_text(encoding="utf-8"))["files"]
    actual = make_manifest(path.parent, (entry["path"] for entry in entries))
    for expected, got in zip(entries, actual["files"]):
        if expected["sha256"] != got["sha256"]:
            raise ValueError(f"SHA-256 mismatch: {got['path']}")
    return len(entries)
