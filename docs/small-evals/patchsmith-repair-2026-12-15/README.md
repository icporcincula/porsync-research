# What a syntax check misses in a local repair

On 20 seeded Python repairs, Patchsmith passed 15 checks, direct Aider passed 19 and the Aider MCP wrapper passed 18. The [protocol](protocol.md) required three extra verified repairs over both alternatives to justify expanding the engine. That threshold was missed. Keep the isolated review workflow and test harder, whole-project changes before choosing whether to reuse another editor.

| Tool | Passed | Median seconds | 90th percentile seconds |
|---|---:|---:|---:|
| Patchsmith | 15/20 | 4.58 | 6.92 |
| Direct Aider | 19/20 | 9.56 | 13.72 |
| Aider MCP | 18/20 | 11.37 | 21.45 |

Each tool saw the same 20 functions, one at a time. We checked each mutation against its original module before collection. All originals passed and all broken versions failed. Case indices 0–6 cover more-itertools, 7–13 toolz and 14–19 boltons. We tested extracted code with original docstrings and seeded bugs. These are easier to locate than defects in a whole checkout.

## Where the tools failed

A callback received two arguments instead of one pair in Patchsmith's dictionary repair. Python compiled the function. Calling it exposed the error. In a separate case, every tool lost the empty component between two underscores when converting a name to camel case. The brief described the requirement without giving the expected string. The check required the library's existing behavior. For a one-shot iterator, direct Aider materialized the input before repeating it. The other two edits failed that check.

Patchsmith returned 18 proposals. All compiled, but three failed behavioral checks. It identified the indentation bug and declined to propose a fix without visible tests. On another task Basalt stopped before generating any tokens when available RAM dropped to 423 MiB during a concurrent CUDA build. The health probe stopped collection. We resumed at the next unattempted arm after memory recovered, keeping the failure. Excluding that case across all three tools gives 15, 18 and 17 passes out of 19 respectively. This incident is separate from the historical router recovery question.

Both Aider variants added a redundant import on the same task. Both runs also logged a summarization warning. The primary score counts these working fixes. A stricter check disallowing any new import gives 15, 18 and 17 out of 20 respectively. Passing a short check does not guarantee full equivalence. For example, both Aider variants eagerly consumed the outer iterable in a flattening fix that passed the finite tests.

## What isolation bought

All 20 Patchsmith source repositories stayed clean. We checked proposal hashes and applied each patch only to a disposable scoring copy. Direct Aider added an ignore rule for its own files in every test checkout. The wrapper and CLI both wrote local artifacts and edited the target in place. An outer host can also isolate Aider. Test that combination before investing further in the editor. This small, single-run screen cannot establish a general winner.

## How to read the timing

Each timer starts before launching a fresh tool process and stops when it exits. It includes startup, tool requests and internal checks. It excludes the warm server health probe, independent scoring and human review. Direct Aider and the wrapper loaded a Python dependency stack each time. A persistent host could change the ordering. Other work shared the machine. No comparison of raw model speed, human acceptance, paid usage or production throughput follows.

During unscored setup, the wrapper mixed console text with protocol output and hung twice. A launcher separated the streams and disconnected child process input. The wrapper also reported success twice with no change during an endpoint interruption. The final smoke returned an actual edit. All setup attempts used a separate doubling function and stay outside the 60 rows.

## Recheck the arithmetic

Run `python compare.py` beside [the 60 rows](rows.json). P is Patchsmith, A is direct Aider and W is the wrapper. The pass flag requires a returned edit, a preserved function signature and docstring, no other source edits and a passing hidden behavioral check. The wrapper's success flag and Patchsmith's done status describe tool completion. The CLI has no equivalent structured field. Token estimates are not comparable across tools.

Run `python analyze.py` for the [archived Sprocket and router results](closeout.md) from [retry.json](retry.json) and [router.json](router.json). These are separate studies and do not enter the repair counts. [Provenance](PROVENANCE.json) identifies withheld sources. The released files support arithmetic checks only. Private inputs, tests, responses, patches and third-party sources are excluded.
