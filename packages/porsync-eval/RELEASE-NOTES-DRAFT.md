# Proposed porsync-eval release

Apply only the fenced content. The seven tracked package files below are
the release set. This editorial draft is excluded to avoid a self-referential
hash. The entries use the original Git bytes without transformations.

## RELEASE.md

Insert after the title and its blank line, before the first dated section.
Leave one blank line after the new paragraph. Use UTF-8 with LF endings.

```markdown
## 2026-12-12 - porsync-eval 0.1.0

[Package and reproduction instructions](packages/porsync-eval/README.md) for offline analysis of released study labels. The package validates repeated trials, computes paired task bootstrap intervals, checks non-inferiority, counts outcome categories and verifies SHA-256 file lists. Both E76 (seed 7602) and E73 (seed 7302) reproduce every saved analysis field at published precision with 10,000 resamples per contrast. E76 uses the 72 tasks in each repeat list despite the pool description saying 32. E73 uses the released brief-step records for descriptive metrics. No new observations or model runs. E39 follow-ups remain open.
```

## MANIFEST.json

Insert these lines immediately after the opening line of the top-level
`files` array. The trailing comma separates the existing first entry.

```json
    {
      "path": "packages/porsync-eval/.gitignore",
      "sha256": "e982c1a92cf30a04a25cc753da3ccb902d964f8d4f778cb7e5a969c0bf6f85ab"
    },
    {
      "path": "packages/porsync-eval/README.md",
      "sha256": "a6d7cb3dc15f41bccce6f64d8f4d8c6e444cadf9e8d7e26ca5b312a093016b56"
    },
    {
      "path": "packages/porsync-eval/pyproject.toml",
      "sha256": "463b56ce33df5e2eb69339598a7403226a89f2ef0a54d22500b6236b1124b6cb"
    },
    {
      "path": "packages/porsync-eval/src/porsync_eval/__init__.py",
      "sha256": "a2c80ee14c44de38b0626b432d57c8dfe4287b2a73178f0cbed739ba7fad30cb"
    },
    {
      "path": "packages/porsync-eval/src/porsync_eval/integrity.py",
      "sha256": "01d81ae60cf0513d5cb28da52d8ff809bdb182850034b167513382cb81847d8b"
    },
    {
      "path": "packages/porsync-eval/tests/test_core.py",
      "sha256": "6b23df74acf861a37b27cff9aa3497ead6f8cd403edafc723d3e116bb384b988"
    },
    {
      "path": "packages/porsync-eval/tests/test_releases.py",
      "sha256": "f0059fcefa9bdfbcfd6978fe17cac7fd0d063786c588ea2c65f407e78959541d"
    },
```

In the existing `RELEASE.md` file entry replace only the SHA-256 line
with the following line. This assumes the pre-edit digest is
`df8e3c4e792104fcd23d276b0300e0895f926400adb890eec6adbdb3d09607d8`. If the release changes first,
recompute the digest from the final edited bytes.

```json
      "sha256": "9a9d54112fd5b16f5606db7e60b0148b78ff8b8e59e52b04c8dca56a62d1ba26"
```
