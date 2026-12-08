# E16 results — Repository navigation controls

**Exploratory closeout, 2026-11-11.** Eleven Qwen3.5-9B arms ran on 51 SWE-bench Lite tasks; 50 have function-level gold. The protocol was not frozen and the automated scorer has not received the planned human audit. Treat these as exploratory results, not a confirmatory ranking.

| Navigation arm | Function in top five (50 tasks) |
|---|---:|
| B — BM25 | 31 |
| K — call graph | 30 |
| G — grep/glob | 29 |
| DQ — catalog query | 28 |
| DS — stale descriptions | 28 |
| D — fresh dictionary | 27 |
| J — go to definition | 27 |
| M — module map | 26 |
| X — Xerj | 26 |
| S — signature map | 24 |
| ORA — reference paths, restricted tools | 20 |

The planned 10-point dictionary improvement (H1) did not appear: D scored 27/50 versus G's 29/50. The proposed 40% saving in tokens read (H2) is not supported by available proxies: average tool-output characters were 23,910 for D and 20,395 for G; average prompt tokens including replays were 86,610 and 73,309. These are not the pre-specified distinct tool-output token metric, so an exact H2 token estimate is unavailable.

The four frontier arms were also close. In a repeat of 20 tasks, grep's function-at-one score changed on three of 19 tasks with function gold; one repeat is a rough noise indication, not a variance estimate. It does not establish a 9B noise floor. Neither the small local gaps nor frontier single-run differences justify ranking the arms.

ORA was given gold file paths but lacked grep and glob, so it is a restricted-tool control, not a ceiling. Empty or malformed submissions also affected it. One task had file-only gold. The first 20 resumed rows in the four-arm batch lack their original task-file hash; raw traces and manifests remain on the run machine. Description labels, judge calibration and a human scorer audit were not performed. The implementation differs from the initial proposal, including AST indexing and BM25 over descriptions; see the [full protocol and run notes](plan.md).
