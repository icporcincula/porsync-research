# Drama 3 voice tuning pilot

17 December 2026. Protocol only. **0 of 64 new takes generated.** One consenting speaker, two short English scripts, fixed weights. Can changing sampling or cleaning the reference reduce audible background noise while preserving identity, clarity and expression?

## Design

[Configuration and eight lines](design.json). Lines are narration stimuli. Each arm gets each line with both seed bases plus its one-based line number. Generate fresh defaults too. Seed matching does not guarantee deterministic audio. Fixed arm order precludes latency comparisons. Each arm tuple gives temperature, top-p and reference. Top-k stays disabled. Only one factor changes per arm. Interactions are untested.

For the cleaned 16 kHz mono reference use FFmpeg highpass at 80 Hz then afftdn with nr=8, nf=-44 and gs=6. Pad 100 ms, trim 400 samples for filter delay and keep the original length and transcript. No backing track, effects, gating or output denoising. Keep both seeds. Resume missing cells only. Report interruptions separately. No selection on incomplete runs.

## Scoring

Measure raw mono PCM in 20 ms blocks. Flag silent if shorter than a block, peak below 0.01 or 90th percentile block RMS below -45 dBFS. Flag samples reaching 32767/32768 magnitude for possible clipping. Record duration, English Whisper small CPU normalized transcript agreement and review flags for content differences, uncertain words and pace. Inspect suspected errors manually. The scorer read eight archived takes using cached transcripts. All eight normalized transcripts matched, two had review flags and none reached the clipping threshold. These setup checks are excluded from the comparison.

Report the median paired change versus default in the difference between the 90th and 5th percentile block levels in dB. Longer pauses can increase that difference. It cannot establish perceived noise or quality. Keep failures in the denominator. Run python analyze.py rows.json on reduced JSON rows with arm, line, seed and status (ok, silent or error). Successful rows also need spread_db, exact, review and clipped. Missing cells remain visible.

For listening, shuffle the four labels independently per line and seed. Use whole-clip RMS targets of 0.07 capped at 0.85 peak. Rate cleanliness, naturalness and voice similarity separately from 1 (poor) to 5 (best). Mark missing words or truncated speech. Record ratings before revealing the key. No automatic default change. Consider a candidate only if it beats the default on cleanliness on at least 10 of 16 pairs, with no drop in median naturalness or similarity, no extra silent or clipped takes and no extra confirmed speech errors. Ties count as no win. These exploratory rules cannot establish generalization.

## Release limits

The private reference, its transcript, cloned takes, listening key, model files and local adapter stay private. Only the protocol, test configuration and offline analysis code are released at this stage. Others can check the arithmetic with reduced rows or repeat the design using their own permitted reference. They cannot reproduce this particular voice from the public files.
