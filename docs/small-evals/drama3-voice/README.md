# Drama 3 voice tuning pilot

17 December 2026. **64 of 64 new takes generated and scored. Listening is pending. The default is unchanged.** One consenting speaker, two short English scripts, fixed weights. Can changing sampling or cleaning the reference reduce audible background noise while preserving identity, clarity and expression?

## Design

[Configuration and eight lines](design.json). Lines are narration stimuli. Each arm gets each line with both seed bases plus its one-based line number. Generate fresh defaults too. Seed matching does not guarantee deterministic audio. Fixed arm order precludes latency comparisons. Each arm tuple gives temperature, top-p and reference. Top-k stays disabled. Only one factor changes per arm. Interactions are untested.

For the cleaned 16 kHz mono reference use FFmpeg highpass at 80 Hz then afftdn with nr=8, nf=-44 and gs=6. Pad 100 ms, trim 400 samples for filter delay and keep the original length and transcript. No backing track, effects, gating or output denoising. Keep both seeds. Resume missing cells only. Report interruptions separately. No selection on incomplete runs.

## Scoring

Measure raw mono PCM in 20 ms blocks. Flag silent if shorter than a block, peak below 0.01 or 90th percentile block RMS below -45 dBFS. Flag samples reaching 32767/32768 magnitude for possible clipping. Record duration, English Whisper small CPU normalized transcript agreement and review flags for content differences, uncertain words and pace. Inspect suspected errors manually. The scorer read eight archived takes using cached transcripts. All eight normalized transcripts matched, two had review flags and none reached the clipping threshold. These setup checks are excluded from the comparison.

Report the median paired change versus default in the difference between the 90th and 5th percentile block levels in dB. Longer pauses can increase that difference. It cannot establish perceived noise or quality. Keep failures in the denominator. Run python analyze.py rows.json on reduced JSON rows with arm, line, seed and status (ok, silent or error). Successful rows also need spread_db, exact, review and clipped. Missing cells remain visible.

For listening, shuffle the four labels independently per line and seed. Use whole-clip RMS targets of 0.07 capped at 0.85 peak. Rate cleanliness, naturalness and voice similarity separately from 1 (poor) to 5 (best). Mark missing words or truncated speech. Record ratings before revealing the key. No automatic default change. Consider a candidate only if it beats the default on cleanliness on at least 10 of 16 pairs, with no drop in median naturalness or similarity, no extra silent or clipped takes and no extra confirmed speech errors. Ties count as no win. These exploratory rules cannot establish generalization.

## Run (17 December 2026)

`python run.py generate --gpu-released` ran on the RTX 5060 Ti after checking that no other process held it. The coding server on 8096 was already stopped and was not touched. Eight launcher calls, one per arm and seed base, generated all 64 takes. They completed without errors or interruptions, using the same fixed weights. Every receipt matched its seed, reference hash, audio hash and line, and the input lock (`inputs.json`) was unchanged. `python run.py score` then ran CPU Whisper small with GPUs hidden and built the 64 RMS-matched blind clips.

| Arm | ok / silent / error | Transcript matches | Review flags | Clipping flags | Median paired change in 90th-5th block spread (dB) |
|---|---|---|---|---|---|
| default | 16 / 0 / 0 | 12 | 5 | 0 | 0.00 |
| temperature 0.85 | 16 / 0 / 0 | 12 | 4 | 0 | +2.23 |
| nucleus top-p 0.85 | 16 / 0 / 0 | 10 | 7 | 0 | +0.94 |
| cleaned reference | 16 / 0 / 0 | 9 | 7 | 0 | +6.26 |

All arms had 16 of 16 paired cells and no missing cells. Seed matching does not make audio deterministic, and one run per cell gives no variance estimate. A larger spread can mean a quieter noise floor or longer pauses, so it does not establish perceived cleanliness. The cleaned-reference arm had the largest spread change and the fewest exact transcripts, which needs listening before it is interpreted. The transcript differences were not checked by ear, so no speech error is confirmed.

**Listening.** `python listen.py page` writes `blind/listen.html`, a private offline page. It shows 16 groups of four shuffled clips with a reference player, 1–5 radio scales for cleanliness, naturalness and similarity, and missing-word and truncation marks. Ratings stay in browser storage until exported as JSON or CSV, and an export can be imported again. The page contains no arm names and never reads `key.json`. After rating, `python listen.py reveal ratings.json` joins the ratings with the key, refuses incomplete ratings and applies the rule above. It does not change the default. No ratings exist yet, and none were invented.

## Reproduction and credits

Run `python analyze.py rows.json` in this directory to reproduce the table from [64 reduced rows](rows.json). The private runner uses the same analyzer. Exact matches compare normalized text. A flag may reflect one uncertain word even when the text matches. These measures cannot rank voice identity or audible noise.

Built with Fish Audio. [Drama 3](https://huggingface.co/fishaudio/drama-3) ran with [UltimateIntent Q2_K weights](https://huggingface.co/UltimateIntent/Fish-Audio-Drama-3-Q2-Q3) through the [Kreative port](https://github.com/Lo-res/ComfyUI-Kreative-Drama3) of the [Drama 3 node](https://github.com/PedroMarinhoDev/ComfyUI-Drama3). [Whisper small](https://github.com/openai/whisper) ran on CPU.

The public files exclude the reference and its transcript, generated audio, blind key, logs, ASR cache, local runner and listening app. The local commands above describe the procedure. The public data supports checking the arithmetic only. An independent run would need its own authorized voice and a new listening set.
