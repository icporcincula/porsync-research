import json

import pytest

import porsync_eval as pe


PLAN = {"order": {"repeat1": ["t"]}, "arms": ["a", "b"], "repeats": 1}
A = {"rep": 1, "task_id": "t", "arm": "a", "success": True}
B = dict(A, arm="b", success=False)


@pytest.mark.parametrize("rows", [
    [A], [A, A], [A, dict(B, rep=2)], [A, dict(B, success=1)],
    [A, dict(B, task_id="u")], [A, dict(B, arm="c")],
])
def test_bad_rows(rows):
    with pytest.raises(ValueError):
        pe.validate_rows(rows, PLAN, "arm")


def test_paired_repeats():
    rows = [A, B, dict(A, rep=2, success=False), dict(B, rep=2, success=True)]
    assert pe.paired_bootstrap(rows, "arm", "a", "b", seed=1, resamples=100) == {
        "point": 0, "ci95": [0, 0], "n_tasks": 1}
    with pytest.raises(ValueError, match="paired"):
        pe.paired_bootstrap(rows[:-1], "arm", "a", "b", seed=1)


def test_margin():
    assert pe.noninferior(-.10, .10)
    assert not pe.noninferior(-.101, .10)
    with pytest.raises(ValueError):
        pe.noninferior(0, -.10)


@pytest.mark.parametrize("name", ["FILES.json", "MANIFEST.json"])
def test_hashes(tmp_path, name):
    data = tmp_path / "data"
    data.write_bytes(b"abc")
    meta = {"sources": [{"path": "original"}]} if name == "MANIFEST.json" else {}
    doc = pe.make_manifest(tmp_path, ["data"], metadata=meta)
    assert doc == {**meta, "files": [{"path": "data", "sha256":
        "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"}]}
    path = tmp_path / name
    path.write_text(json.dumps(doc))
    assert pe.check_manifest(path) == 1
    data.write_bytes(b"changed")
    with pytest.raises(ValueError, match="data"):
        pe.check_manifest(path)
    data.unlink()
    with pytest.raises(FileNotFoundError):
        pe.check_manifest(path)


def test_invalid_paths(tmp_path):
    with pytest.raises(ValueError):
        pe.make_manifest(tmp_path, ["../other"])
    (tmp_path / "a").touch()
    with pytest.raises(ValueError):
        pe.make_manifest(tmp_path, ["a", "./a"])
