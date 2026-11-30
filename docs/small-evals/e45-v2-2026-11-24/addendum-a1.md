# E45 v2 addendum A1: GPU guard false positive (private)

Date: 2026-11-23. Authorized by the user ("Go ahead with option 1").

**Defect.** The frozen v1 preflight (scripts/e45_run_task.py:41, unchanged) fails closed on every 
vidia-smi --query-compute-apps client except llama-server. Under Windows WDDM, the desktop compositor and shell (dwm, explorer, browsers) always appear as `[Insufficient Permissions]` or `[N/A]`, so every local arm deferred with exit 75. Found when v2b (local arm, slot 1) deferred; the GPU held 381 MiB and no llama-server was running. v2a was a frontier draw and never reached the check.

**Change (v2 only; no v1 file edited).** `scripts/e45v2_run_task.py` adds `preflight_v2` as the default `check`. It wraps v1 preflight and filters the GPU client list: a client is dropped only if its image name resolves (tasklist) to a non-compute process. It stays blocking for compute-type images (python, ollama, lms, llama-*, ffmpeg), for any client whose name cannot be resolved, and, when no llama-server is present, for GPU memory used above 2048 MiB. The one-GPU-job rule is unchanged; the E21/E43 job check and the :8090 health and alias checks are the unchanged v1 code.

**Operator step.** The runner never starts servers. Start and stop the pinned local server with the local server launcher script (`start|stop|status`; path withheld) (same build b50-8d60873, model UD-IQ3_XXS, flags as the E44 scored arm). Stop it after the batch.

**No effect on recorded data.** The slot draw, plans, verdict rule and log are untouched. The deferred v2b slot (task_id 80e9e60d-4d00-4ac9-8d47-1c3f0b22e3fb) resumes with `--task-id`; no arm is re-drawn.

Hashes: e45v2_run_task.py sha256 4d6fc7b095a2da4cee430ff97f6a3571d5fcebd93d23dd98fb5bd80e35ca57f4; e45_server.ps1 sha256 b812f5fd9930f4809fa1a535da17aaa66cbf9e7d181b1eeb1640635aa03136f3. Tests: tests/test_e45v2_gpu_guard.py (4); 95 e45 tests pass.
