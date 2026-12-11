> Selected record, prepared 2026-12-11. Collection is complete (256 of 256 attempts: 128 FreeHand and 128 Patchsmith v5). Earlier sections describe the 2026-12-04 freeze and the 2026-12-05 to 2026-12-08 interruptions as they stood on their dates. See [results](results.md) and the [package README](README.md).

# E66 Stage B - freeze record (2026-12-04)

Frozen before any scored attempt. Builds on the private freeze-plan draft (sections 1 to 1e hold the development evidence). Stage B go given by the user on 2026-12-04 ("Go. Do stage b"). Subscription CLI only, no paid API.

## Question and matrix

Does Microsoft FreeHand (pinned `890235e3245e0ce34ab41c42e99431d48497c266`) match Patchsmith v5 (local-only, router off) on success and throughput when both run the same local models in the same container image? Models: Inkling 2 Mini UD-IQ3_XXS and Ternary Bonsai 2.5 27B PTQ1_0. 32 tasks x 2 repeats x 2 harnesses x 2 models = 256 attempts.

## Pool

32 scored tasks, eight in each of four coding families: bounded bug fix, small feature, multi-file change and refactor; 16 Python and 16 JavaScript. Eight development tasks were excluded. The final freeze treats each scored task as its own subject and fixture: 32 task clusters, not four families or 16 source-family pairs. Earlier authoring notes described 16 theme pairs; that description is not the frozen analysis unit. Private pool implementation and identifiers are withheld.

## Frozen settings

| Item | Value |
|---|---|
| Servers | Inkling: llama.cpp `build-master` b50 `-fa on --cache-type-k q8_0 --cache-type-v q8_0 -ub 256 -b 256 -c 32768 -np 1`, port 8090, temp 1.0, top_p 1.0, top_k 0, min_p 0. Bonsai: PrismML `prism-b12178-03ec600`, `-c 32768 -np 1`, port 8092, temp 1.0, top_p 0.95, top_k 20, min_p 0, presence_penalty 0. Thinking at server default. |
| Isolation | image `e66-harness:dev` (id below), fresh container per attempt, `--cpus 4 --memory 4g`, hidden suites scored on the host from the sealed folder, network only to the host model port through the proxy |
| Proxy | `proxy.py`, identical for both arms, ports 8190 / 8192. Retries upstream 5xx or connection failures twice, 5 s apart, before any byte reaches the harness (transport-level, not an attempt retry). Logs server-reported usage. Enforces the generated-token cap. |
| FreeHand | `openai-chat`, `reasoning_effort` medium, compaction off, `unbounded_connection_retries` false, `context_window` 32768, `request_extra.max_tokens` 8192 (`ct_fh.sh`) |
| Patchsmith | `implement_local`, router off, `PS_MAX_TURNS=25`, `PS_CTX_BUDGET=28000`, `PS_COMPLETION_CAP=8192`, `PS_REQUEST_TIMEOUT=1200`, `PS_BUDGET_MODE=context`, one attempt, no memory or escalation. `.patchsmith/` is excluded from git in the workspace (runner level, disclosed; see draft 1e). Checkout is branch `feature/e39-router`, HEAD `5984826e`; its git state could not be read as a work tree, so it is pinned by the content hash below. |
| Caps | 1,200 s per attempt (container killed at the limit), 65,536 generated tokens (`completion_tokens`, summed from server usage, checked before each request so the last request can overshoot; once reached the proxy refuses further requests with HTTP 400), 8,192 per request. The workspace is scored as left when a cap ends the attempt; `timed_out` and `cap_hit` are recorded. |
| Reset | Server restarted before every attempt (slot erase is not implemented by the Bonsai server): empty prompt cache and fresh slot for every attempt in both arms. |
| Order | Per model: arm A (FreeHand) repeat 1, arm B (Patchsmith) repeat 1, B repeat 2, A repeat 2; repeat 2 uses the reversed task order; task order shuffled with seed 6604 (private ordering helper). Model blocks interleaved ABBA across models (`run_stage_b.ps1`). Serialized GPU. |
| Success | Hidden suite passes and no protected-file or forbidden-pattern violation. |
| Invalid rows | Only container/host/GPU infrastructure failures that are arm-independent. A server grammar 500 that the proxy cannot recover (seen on the Inkling build as `Unexpected empty grammar stack after accepting piece: bash`) is **not** invalidated: it is flagged `server_error`, counted as a failure in the primary analysis (both arms are exposed), and reported with a sensitivity analysis excluding flagged rows. |
| No retry, no resume | The runner refuses to overwrite or rerun an existing attempt; any block failure stops the run. Continuing after a stop needs a new user go. |
| Collection ceiling | 72 wall-clock hours; the driver does not start a block after that. |
| Analysis | the private offline analyzer: per-model success difference (FreeHand minus Patchsmith), task-clustered percentile bootstrap, 10,000 resamples, seed 6602, margin -0.10; throughput ratio point at least 1.15 with lower bound above 1.0 and a complete matrix for `efficiency_candidate`. Both models reported separately; the model-by-harness interaction is exploratory with no capability claim. Expected verdict for most contrasts: `inconclusive` (precision option A). |

## Hashes

SHA-256 (full list in `[private run artifact]` and `[private run artifact]`):

- Inkling GGUF `FD9CCEDAE17C1BB89744612FBB46730B5275F2A342133D0419776BD1AE311657`
- Bonsai GGUF `929560EC9D37CF3CADD4B00CC87B51C570082A628DD830B4692DC0B2ED18DBBE`
- Inkling llama-server `27BDBBEFDD69F5A269648F91F1E74587CC217BF7D0CCF92AF3D625400394DDA0`
- Bonsai llama-server `43A05E83B3FD7865B95927907B20F470555A3C47D9FAA96DF4EE516D8E5E65BD`
- image `sha256:e6c4b68ac87ac7ffc45653247144e4c56be5d220f51e02bd8bc97d66700fed83`
- Patchsmith checkout content hash (1,261 files) `c1defd76c78ec492c83ee6673a5d034369d4ecb4578ee8f97a7ba1683838df89`
- `proxy.py` `077A9CBE...8A5E`, `ct_ps.py` `0FDC514E...1758`, `ct_fh.sh` `45A76A21...15AD`, `stage_b.py` `7AA4C0BC...C87A` (amended 2026-12-04 before any scored attempt: the first launch hung because the server-restart call captured a pipe that the llama-server child kept open; the restart now writes to a file; no data had been produced, test restart took 14 s), `run_stage_b.ps1` `5CED48C4...B9BB8`, `server.ps1` `F010D0A1...D1AA`
- Private pool/source hash shorthand omitted from this selected copy.

## Known limitations carried into the results

- Development evidence (single attempts, 8 tasks) showed Patchsmith ending early on Bonsai (loop detection after reading many files without editing) and the Inkling grammar 500; both are reported as observed behaviour, not removed.
- The Patchsmith `.patchsmith/` exclusion and the proxy are runner-level differences versus a bare run and are disclosed.
- Patchsmith's input budget (28,000) is provisional-by-development and is not equal to FreeHand's unlimited-to-32,768 behaviour.
- Inkling uses q8 KV and ubatch 256; Bonsai uses defaults (artifact difference across models).
- Smoke test of the Stage B runner (1 Bonsai task per arm, `[private run artifact]`) ran before this record; not part of the data.

## Interruption and resume (2026-12-05)

A Windows update reboot at 00:30 on 2026-12-05 killed the run during block 5 (inkling, repeat 2, patchsmith) after 159 recorded rows (last row 00:25, order_index 30). The in-flight attempt `[private task]` had no row; its directory was kept as `*.interrupted-no-row` and the task was run fresh. Resume added `E66_B_RESUME=1` to `stage_b.py` (skip recorded rows, set aside an unrecorded attempt dir) and `run_stage_b_resume.ps1` (blocks 5-8). No recorded row was rerun or changed; matrix, caps, order and scoring unchanged. Resumed 07:04. The interruption is an infrastructure event, not a model outcome.

## Paused by user (2026-12-05)

Run stopped by the user at 195 of 256 rows (blocks 1-6 complete; block 7, bonsai repeat 2 freehand, 3 of 32 done). The in-flight attempt `[private task]` had no row; the resume path sets its directory aside. While paused, a defect was found: the Patchsmith arm ran without `PS_HARNESS=v5` (`ct_ps.py` never sets it), so all 128 Patchsmith rows are base-harness data, not v5. Not analysed as v5. Resume needs a protocol amendment (set `PS_HARNESS=v5`, 30 turns, 30000 ctx budget, check remaining settings against E52) and a rerun of the Patchsmith arm; the FreeHand rows remain valid. Nothing resumes without the user's go.

## Resume checklist (noted 2026-12-05, not yet authorised)

Nothing below runs without the user's explicit go.

1. **Patchsmith defect amendment.** `[private run artifact]` does not set `PS_HARNESS`, so all 128 Patchsmith rows ran the base harness. Amend the protocol and set `PS_HARNESS=v5`, `PS_MAX_TURNS=30`, `PS_CTX_BUDGET=30000`. Check the remaining settings and the E52 client wrapper (temperature, thinking) against the private E52 client wrapper first.
2. **Finish the FreeHand arm.** Block 7 (bonsai r2, 3/32 done) and block 8 (inkling r2, untouched), about 61 attempts, with `run_stage_b_resume.ps1` (`E66_B_RESUME=1`). Recorded rows are never rerun.
3. **Rerun the Patchsmith arm as v5.** All 128 attempts (about 9-10 h), written to a separate or tagged result path. The 128 base-harness rows stay as a separate record and are not analysed as v5.

After that: run the private offline analyzer and write the results record. Ask before any public-evidence update, article or push.

## Amendment 2026-12-07 (user: "run ps harness v5 as well"; FreeHand finish also started)

Done before any v5 attempt. `[private run artifact]` is `ct_ps.py` plus `PS_HARNESS=v5`, `PS_MAX_TURNS=30`, `PS_CTX_BUDGET=30000` (nothing else changed). `stage_b.py` gained an env hook `E66_PS_SCRIPT` (default unchanged: `ct_ps.py`) so the v5 arm runs through the same runner and proxy. The v5 rows go to a separate root, `[private run artifact]` (set via `E66_B_ROOT`); the 128 base-harness rows in `[private run artifact]` stay as a separate record and are not analysed as v5. Driver: `[private run artifact]` (log `[private run artifact]`): FreeHand blocks 7-8 resume first (`E66_B_RESUME=1`, recorded rows never rerun), then the four Patchsmith v5 blocks (bonsai 1, inkling 1, inkling 2, bonsai 2). No retries; a failing block stops the run.

Not checked: this runner uses Patchsmith's own client (temperature 0, thinking off), not the in-process E52 wrapper in the private E52 client wrapper (sampler 1.0/0.95/20, thinking per arm). The v5 arm therefore differs from E52 in client sampling; disclose in the results. Hashes of `ct_ps_v5.py`, amended `stage_b.py` and the driver are not yet added to the hash record.


## Stopped by user (2026-12-08)

(Historical; the run was resumed and completed on 2026-12-11, see the last amendment.) E66 stayed stopped at 224 of 256 rows. The user stopped it after the Patchsmith v5 driver's block 8 (Inkling) first server restart (`server.ps1 inklingq8`) timed out after 400 s, an infrastructure failure that was not retried. Block 8 (Inkling) and the Patchsmith v5 reruns were never run. The user's reason for stopping was that the question they wanted answered was E68 (Qwen4 + Bonsai), not E66. This is a user decision, not a model or harness failure. No E66 lift or non-lift claim is made from the partial set.

## Publication preparation qualification (2026-12-08)

(Historical, as of 2026-12-08; superseded by the 2026-12-11 amendment below, after which collection was completed.) The stopped state above was current on that date. The 2026-12-07 amendment was preparation, not completed v5 collection. No Patchsmith v5 rows exist in the designated results file at preparation time. The 400 s restart timeout preceded block 8 attempts; it is not a failed coding row. The original abbreviated runtime hashes remain abbreviated and are not expanded or independently certified here. Earlier ask-before-publication instructions are historical: this selection is preparation only, with publication reserved for integration.

## Amendment 2026-12-11 (user go to finish Stage B)

Resume authorised by the user on 2026-12-11. Done before any further scored attempt. The Basalt scheduled task was stopped because it holds the GPU, and restarted after the run. A new driver (`[private run artifact]`) finished FreeHand Inkling repeat 2 (resume mode, recorded rows never rerun) and then ran the four Patchsmith v5 blocks (Bonsai 1, Inkling 1, Inkling 2, Bonsai 2) into a separate result root with the v5 launcher (`PS_HARNESS=v5`, `PS_MAX_TURNS=30`, `PS_CTX_BUDGET=30000`). A failing block stops the run; there were no retries. The Inkling server restart that timed out on 2026-12-08 was tested before launch and passed in 18 s.

Hashes (SHA-256) at the time of resume: v5 launcher `063C75E58E4E36372A185C14EF1EC9E9F354F0C477508541EB267670DE546CF9`; Stage B runner (amended 2026-12-07 with resume, root and launcher hooks) `A0A629419DE9FA9BBB42A0C0D61780EF6A7848F58804578B05933AD3E4BA0B31`; resume driver `76EC6F8589321D6FC7A16C19758F345B7635F54C821A20B0FD1999998B0B0434`.

Disclosure carried into the results: the v5 arm uses Patchsmith's own client (temperature 0, thinking off), not the in-process E52 wrapper (sampler 1.0/0.95/20, thinking per arm), so client sampling differs from E52. The 128 base-harness Patchsmith rows from the earlier run stay a separate record and are not analysed as v5.

### Update 2026-12-11: FreeHand complete, v5 start failed once (missing model file), restarted

FreeHand finished at 128 rows (Inkling repeat 2 ended about 11:10), completing the 256-attempt matrix once the v5 arm was added. The first v5 block (Bonsai repeat 1) failed before any attempt was scored: the Bonsai GGUF had been deleted from its folder since 2026-12-08 (cause unknown), so the server could not load it and the 400 s start timeout fired. The file was re-downloaded from the original pinned URL (`prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, revision `28a7093cc25bc151cc2b284c5570f12ce343fdcf`, 5,993,834,848 bytes) and its SHA-256 equals the frozen hash `929560EC9D37CF3CADD4B00CC87B51C570082A628DD830B4692DC0B2ED18DBBE`; the server then started in 8 s. The seeded attempt directory from the failed block (no row, no output) was set aside by the resume hook. The v5 blocks were relaunched with a v5-only driver (SHA-256 `47AC0EAE6004B1F15ED0B43C3F199E4691E535625EF848D147B6B1EE02DCB208`; same four blocks and settings plus resume mode) and ran 11:32 to 17:10 on 2026-12-11. This was an infrastructure event, not a model outcome; no scored attempt was lost or rerun.

The analysis input (128 FreeHand rows plus 128 v5 rows, no duplicates, none invalid) has SHA-256 `686B06F88357ADC0F9D654996ED4DDB0011028AC61716E4491843CF891442201`.
