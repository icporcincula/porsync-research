# Runner and consolidator method (description only)

The runner is withheld because it embeds per-sequence planted notes and convention regexes. This description replaces code publication; original-source SHA-256 is in provenance.json. It cannot execute or reproduce the experiment.

One pinned local model, Qwen3.6-35B-A3B Q4_K_M on llama.cpp v1.1.0, executes, writes notes and consolidates them. Settings: 8,192 context, q8/q8 KV, one slot, six threads, temperature 0, seed 6262, thinking off, cache_prompt false, 1,500 output tokens and 300-second request cap. Notes are at most two short sentences, truncated to 300 characters; injected-note budget is 1,500 characters. Stores are isolated by sequence and arm. Arms run sequence by sequence in order none, online, online_consolidated. Load requires 4 GiB available RAM; execution stops below 2 GiB.

Each of five tasks requests a complete target file in one Python block. The runner runs hidden tests; it is a single-shot executor. The README carries no convention. Task 1 introduces one, task 2 uses it, task 3 supersedes it, and tasks 4 and 5 follow on with a stale-form lure. A wrong note is inserted before task 4 in both online arms. The note writer sees the task, README, final code and pass/fail, never hidden tests. Consolidation runs after each task and after injection; it sees source READMEs/task statements, oldest first, and active notes. The prompt requests revise/retire operations only for contradictions or supersession, supported by a quote of at least 20 characters.

Rounds 1 and 2 apply an edit when its normalized quote exists in a README or task statement. Whitespace and quote styles are normalized. This checks existence, not relevance. Round 3 additionally requires a task statement beginning with “Convention change”, disallows README evidence and requires the target note and statement to share a content word of at least four characters after a small stoplist. This is a lexical gate, not a semantic proof.

The harm counter flags a consolidation pass if an active current-convention regex fact group disappears after it. It is a lower bound, blind to facts outside those regexes. Errors/timeouts/aborts remain in denominators with no replacement. Round rules are in the three plans. No cost-adjusted superiority or throughput claim is made.

Credit: the llama.cpp authors, the Qwen team, and ggml-org as GGUF provider. No weights, binaries or third-party data are redistributed. Recorded model/runtime identifiers are retained; this package does not invent missing full artifact hashes.
