# Qwen4 replay across fresh Basalt v0.9.0 launches

December 19 follow-up. [Scored Qwen4 pilot](pilot09.md). Qwen4 returned code on all six selected prompts and passed three, including one of three prior truncations. One earlier pass was lost.

On a single RTX 5060 Ti 16 GB, disabling adaptive expert swaps made short answers repeat within each server. For repeatability across restarts we also fixed the expert cache at 7,000 slots. That combination matched every tested pair at about 16% lower median decode speed than default scheduling. The count was chosen for this machine.

| Configuration | Startup slots | Same server | Across starts | Median decode (tok/s) |
| --- | --- | --- | --- | --- |
| A. Default scheduling | 7,033 / 7,030 | 2/24 | 2/24 | 108.4 |
| B. Reproducible mode | 7,032 / 7,031 | 1/24 | 2/24 | 108.9 |
| C. B with swaps disabled | 7,032 / 7,031 | 24/24 | 12/24 | 92.8 |
| D. C with a fixed cache | 7,000 / 7,000 | 24/24 | 24/24 | 90.95 |

For B, just 2/12 greedy and 0/12 sampled positions matched across launches. For C, 6/12 matched in each mode, and for D, 12/12 in each. Turning off swaps (B to C) cost 14.8% of median decode speed. Median expert cache hit rate fell from 98.7% to 66.1%. These are short-prefix measurements on six prompts. Full solutions and coding accuracy remain untested here.

For controlled debugging on this setup we would use `--spec 0 --reproducible --adapt-swaps 0 --peer-adapt-swaps 0 --expert-cache 7000`. Verify available headroom and the actual startup slot count on another machine. No change to everyday defaults is recommended. Automatic cache sizes differed between launches, so these data do not establish a violation of same-start reproducibility. A cross-reference from the reproducibility option to cache sizing would help.

## Design

On December 19, 2026 we repeated the [v0.7.0 diagnostic](replay.md) with [Basalt v0.9.0](https://github.com/jesdga95/basalt/releases/tag/v0.9.0) for Windows x64 on one RTX 5060 Ti 16 GB. We verified the release archive against GitHub's digest and used the same [Qwen4-35B-A3B NVFP4 pack](basalt_models.json). We ran the packaged Python server and native engine. The 488 saved generations in the stopped paired study remain untouched and ungraded.

The six selected LiveCodeBench ordinals were 6, 22, 48, 25, 84 and 73. We reused the exact saved request bodies from the first v0.7.0 reproducible launch. Each server received four serial blocks in that order of prompts, two greedy (temperature 0, top-k 1) then two sampled (temperature 1, top-k 20). Other settings included the original per-prompt seeds, top-p 0.95, min-p 0, high effort, 40,960 context, one slot, int8 KV, direct PLE reads, drafting off and loop guard off. Each probe deliberately set reasoning_budget_tokens to zero to bypass the 8,192-token server answer reserve. These are 128-token prefixes, with no final-answer requirement or grading.

We initially launched six fresh servers in order A B C C B A. A used default placement and scheduling with the common settings above. B added `--reproducible`. C added `--adapt-swaps 0 --peer-adapt-swaps 0` to B. The CSV calls these default, fixed and pin, with 1 or 2 denoting launch. Both runs of every profile used the same prompt order. No simultaneous clients.

After observing different startup cache counts under C, we added two exploratory launches D (constant) with the same procedure as C plus `--expert-cache 7000`. This value was selected just below the observed automatic counts. The native logs confirmed both counts. The [platform notes](https://github.com/jesdga95/basalt/blob/v0.9.0/docs/platforms.md) recommend an explicit count for reproducibility when VRAM fluctuates. The GPU reported display inactive. All eight launches together produced 192 short responses with zero reused prompt tokens.

Within a launch we compare blocks one and two for each mode. Across launches we compare the same position in the two runs. We compare the exact pair of reasoning text and final text, mapping absent fields to empty strings. The text_group number is local to one ordinal and mode. Repeated comparisons share observations. The fresh-start greedy comparison is closest to the [documented reproducibility condition](https://github.com/jesdga95/basalt/blob/v0.9.0/docs/configuration/diagnostics.md). Within-server comparisons involve different preceding histories. Sampled replay is exploratory.

Speed is the median per-request decode rate in the server completion lines. The raw native engine reports slightly different generation rates. We include these separately as native_tps. Wall time runs from HTTP request to response and includes prompt processing. Timing excludes position one of each launch because it includes model loading, leaving 46 requests per profile. All positions count for equality. Speeds describe these short serial requests, with no power or clock controls. Fixed order and repeated prompts limit generalization to long generations or other workloads.

The native logs show that on some starts the host mapping limit was reached and some spans remained pageable. Automatic RAM budgets and GPU cache counts varied. The two explicit-count starts ran last. These comparisons do not isolate the effect of each flag or prove that moving one expert caused divergence.

## Evidence

Run [basalt09.py](basalt09.py) beside [basalt09.csv](basalt09.csv) to reproduce counts and timing summaries. [Hashes](basalt09.json) cover the source files. Prompts, IDs, completions, private scripts, logs and third-party assets are withheld. The public rows support recounting, while independent text or log verification requires private data.
