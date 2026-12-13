"""Verify released hashes and headline counts (no model calls)."""
import hashlib, json
from pathlib import Path

root = Path(__file__).resolve().parent
files = json.loads((root / "FILES.json").read_text())
for path, sha in files.items():
    assert hashlib.sha256((root / path).read_bytes()).hexdigest() == sha, path
rows = [json.loads(l) for l in (root / "rows.jsonl").read_text(encoding="utf-8").splitlines()]
assert len(rows) == 162
for arm, n in [("none", 11), ("self", 16), ("astra", 18), ("sol", 14), ("opus", 21), ("vague", 13)]:
    g = [r for r in rows if r["arm"] == arm]
    assert len(g) == 27 and sum(r["passed"] for r in g) == n, arm
print(f"Verified {len(files)} file hashes and 162 rows.")
