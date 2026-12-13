# Who writes the brief? SWE-bench Verified Django, six arms

Prepared 2026-12-13. **One run, 27 valid Django tasks per arm, six arms (five plus a vague-brief arm added the same day); exploratory, no claim rule.** Local coding baseline (Qwen4-35B-A3B on Basalt v0.7.0, NVFP4, implementer Patchsmith v5, 30 turns, 30,000-token input budget). The brief is appended to the implementer prompt as `# Brief`.

Arms: no brief; Qwen4 self-brief; briefs authored by `gpt-6.2-astra`, `gpt-6.1-sol` and `claude-opus-5-5`, all at medium effort. Result (passed of 27): **none 11, self 16, Astra 18, Sol 14, Opus 21, vague 13.** Exact two-sided sign tests on discordant pairs, uncorrected: Opus vs none 11-1 (p=0.0063); Astra vs none 8-1 (p=0.039); self vs none 8-3 (p=0.23); Sol vs none 5-2 (p=0.45); Opus vs Sol 7-0 (p=0.016); Opus vs Astra 4-1 (p=0.38); Opus vs self 7-2 (p=0.18).

**Vague arm** (`claude-opus-5-5`, medium effort, told to give diagnosis only: no function, class or attribute names, no plan steps; 73-91 body words): 13/27, vs none 6-4 (p=0.75), vs Opus 2-10 (p=0.039), vs self 4-7, vs Astra 3-8, vs Sol 4-5, all uncorrected. It does not beat no brief and trails the specific Opus brief, consistent with the Opus lead coming from prescriptiveness, but this is one run. Its briefs are concept-level rather than blind (django-10554 names shared-versus-copied subqueries) and django-14034's rests partly on the author's recall of the real fix. Lexical check: 0 fences, 0 verbatim gold lines, 0 new identifiers. See [results.md](results.md).

## Offline verification

Python 3 standard library only, from this directory:

```sh
python -B scripts/analyze.py
python -B verify.py
```

`analyze.py` recomputes pass counts, mean turns and the sign tests from `rows.jsonl` and requires equality with `analysis.json`. `verify.py` checks released hashes and row counts.

## Limits and reproduction boundary

Scoring is a disclosed simplification, not the official SWE-bench harness: the hidden test patch is applied in the per-instance Docker image, the test modules must exit 0, the diff must be non-empty, and edits under `tests/` fail the attempt. Scaffold, turn limit and sampling differ from published setups, so numbers are not comparable to leaderboards. Single run, small n, many comparisons without correction. The Astra, Sol and Opus authors ran as delegated Codex/Claude sessions (no internet, no other tasks' files, no code diffs, under 400 words), not literal `codex exec` or `claude -p`. Opus briefs were the most prescriptive (file-by-file plans); a lexical check against the gold patch found no code fences in any arm, one-line verbatim gold snippets in 6 Opus, 1 Astra and 0 Sol briefs, and the Opus lead held on the 21 tasks without a hit (none 10, self 13, Astra 16, Sol 13, Opus 18). The check is lexical and cannot catch a fix described in plain prose. Three tasks were invalid and excluded (`django__django-16145`, `-13343`, `-11138`). Brief arms from DeepSeek and MiMo through opencode were attempted and dropped (free tier capped); they carry no result.

Released: reduced rows (task ID, arm, saved success label, status and reason codes, turns, seconds, diff size, test-touch flag), `analysis.json`, task ID list and original row-file hashes in [PROVENANCE.json](PROVENANCE.json), and the comparison and leak-check scripts (the leak check needs private briefs and the SWE-bench file, so it is not rerunnable from this package). Withheld: briefs, generated patches and diffs, test output, transcripts and raw logs. SWE-bench Verified is a public third-party dataset; no redistribution rights or endorsement are implied. No paid API spend.
