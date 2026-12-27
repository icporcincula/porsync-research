# Batch 2 protocol, written 2026-12-27 before any batch 2 model run

Same 34 items and labels as the earlier comparison (16 defective, 13 usable, 5 ambiguous and unscored). Heavily reused set: a screen, not proof.

Setups
- prod: production prompt and image (six-frame sheet for clips), thinking off, 1600 tokens, no schema, default image sizing. Same as batch 1. Arms: q9, g12, e14.
- new: thinking on, JSON schema, stills as is, clips as six separate 576x1024 frames at the sheet's own time points, 1024 to 1120 image tokens per image (llama.cpp), thinking budget 2048, 4096 output tokens, 16384 context. Arms: q4 (Qwen3.5-4B), q9 (Qwen3.5-9B), g12 (Gemma 4 12B), e14 (Qwen4-14.8B Edge-VL), qwen4 (current reviewer, Basalt 0.7.0, effort low, its own thinking budget and image sizing).
All: temperature 0, seed 109, one pass.

Grading: answers shuffled and arm names hidden. A hit needs the labelled defect in the defects list. Denials, generic complaints, other defects and unparseable replies score no hit.
Also reported: false alarms on the 13 usable items (score below 90; any defect listed), AUC, invalid replies, median seconds, dedicated GPU memory, server RAM.

Decision: a small model is worth fine-tuning at 8/16 or more in either setup. Replacing Qwen 4 needs fresh shots regardless.
Extra: e14 is also timed on a few items with experts in system RAM.

Amendment 1 (before any small-model run, after a 3-item Qwen 4 smoke test): thinking budget raised from 2048 to 3056 tokens, matching the budget Basalt picks for a 4096-token output cap.
