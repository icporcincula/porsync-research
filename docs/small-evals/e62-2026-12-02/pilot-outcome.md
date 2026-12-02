# Development pilot only: 108 accepted attempts

| Cell | Prompt tokens per attempt | A llama.cpp q8/q8 | B HyperStrata q8_0 | C HyperStrata q4_0 |
| --- | --- | --- | --- | --- |
| short | 4094 | 12/12, 40.3 s | 12/12, 22.7 s | 12/12, 23.0 s |
| medium | 24569 | 12/12, 253.8 s | 12/12, 104.3 s | 12/12, 122.9 s |
| long | 114788 | 12/12, 1612.6 s | 12/12, 690.6 s | 12/12, 1023.6 s |

Elapsed seconds are summed request elapsed time per 12-attempt block, excluding load and warmup. All arms scored 100%, so this pilot carries no accuracy information. No coding throughput ratio or accuracy difference is reported. The invalid short-A block is excluded and retained separately; do not pool it with accepted rows.

Configured contexts: 8192, 32768, 131072; target inputs: 4096, 24576, 114688. Actual tokens are shown above. Blocks ran short ABC, medium BCA, long CAB, not interleaved. Minimum available RAM: 8595 MiB; minimum free VRAM: 1093 MiB, against a 1024 MiB stop line. No accepted-row timeout, reasoning leak, guard stop or OOM was recorded.
