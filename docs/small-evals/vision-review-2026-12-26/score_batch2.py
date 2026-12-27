import json, statistics as S
from pathlib import Path
for arm, rows in json.loads(Path(__file__).with_name("results-batch2.json").read_bytes()).items():
    bad = [r for r in rows if r[1] == "bad"]
    good = [r for r in rows if r[1] == "good"]
    assert (len(rows), len(bad), len(good)) == (34, 16, 13)
    auc = S.mean((g[2] > b[2]) + 0.5 * (g[2] == b[2]) for g in good for b in bad)
    print(arm, "| hits", sum(r[4] for r in bad), "| with reason", sum(r[5] for r in bad), "| usable flagged", sum(r[6] > 0 for r in good),
          "| usable <90", sum(r[2] < 90 for r in good), "| AUC", round(auc, 3), "| median s", round(S.median(r[3] for r in rows), 1))
