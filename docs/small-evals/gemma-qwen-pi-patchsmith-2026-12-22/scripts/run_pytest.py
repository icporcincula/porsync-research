"""Run pytest against a source snapshot in the cwd, without installing it.

Puts <cwd>/src (or <cwd>) first on sys.path and exposes minimal package
metadata (name and version from pyproject.toml) from a temporary directory
outside the checkout, so importlib.metadata.version() works. Disables the
cache provider. Used by validation, by every arm's test command and by scoring.
"""
import os
import sys
import tempfile
import tomllib

import pytest

root = os.getcwd()
src = os.path.join(root, "src")
path = src if os.path.isdir(src) else root
sys.path.insert(0, path)
os.environ["PYTHONPATH"] = path  # child interpreters started by tests
with tempfile.TemporaryDirectory() as meta:
    try:
        with open(os.path.join(root, "pyproject.toml"), "rb") as f:
            project = tomllib.load(f).get("project", {})
        name, version = project["name"], project["version"]
        info = os.path.join(meta, f"{name}-{version}.dist-info")
        os.mkdir(info)
        with open(os.path.join(info, "METADATA"), "w", encoding="utf8") as f:
            f.write(f"Metadata-Version: 2.1\nName: {name}\nVersion: {version}\n")
        sys.path.append(meta)
    except (OSError, KeyError, tomllib.TOMLDecodeError):
        pass
    code = pytest.main(["-p", "no:cacheprovider", *sys.argv[1:]])
sys.exit(code)
