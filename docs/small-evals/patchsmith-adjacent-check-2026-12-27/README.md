# Would a second, adjacent check have caught the wrong patches?

December 27, 2026. Exploratory. Follows the [gate follow-ups](../patchsmith-gate-followups-2026-12-27/README.md). CPU only, no model run, no default changed.

- **Mostly no.** One adjacent edge case per bug, written from the issue alone, caught 3 of the 26 wrong attempts that had passed the reproducer. All three are the same patch, so that is 1 of 22 distinct patches and 1 of 9 bugs. It never rejected the upstream fix on these nine.
- **Two of the nine bugs are doubtful as "wrong".** The patches do what the issue asks. They fail because the withheld upstream tests want a helper function or a return type that the issue never mentions.
- **Writing checks from the issue alone is error-prone.** On 18 fresh bugs, 13 reproducers were valid. Only 12 bugs ended with two valid checks.
- **There is still no fresh result for Qwen4.** That needs model runs.

**Recommendation:** don't add a mandatory adjacent check yet. First use the issue's own example exactly, including its full expected output. Keep the gate on, recovery off, and review every patch.

## 1. The nine bugs every mode got wrong

In the earlier run, all three modes handed over wrong patches for the same nine bugs: 27 attempts, 23 distinct patches. One attempt had already failed the reproducer, which leaves 26 attempts and 22 patches.

An AI agent wrote and hashed the nine adjacent checks after reading only the issue and the existing reproducer. A script then read just those 27 patch files, checked each hash and returned outcomes. No agent saw patch text, errors or logs. All 27 rescored results match the earlier ones.

| Bug | Distinct patches | Adjacent check | What the patches miss |
|---|---|---|---|
| r11#01 | 1 | **caught** | a callback that needs the owning object |
| r11#29 | 3 | missed | the feature used alone, without a second user of it in the same class |
| r15#09 | 3 | missed | the issue's exact example, which has no final newline |
| r15#27 | 3 | missed | a sibling operation; only the one in the issue was checked |
| r13#31 | 3 | missed | falls back to the wrong alternative format |
| r13#19 | 2 | missed | one value and length still shows a raw identifier |
| r16#40 | 3 | missed | an argument passed by keyword |
| r01#18 | 3 | missed | nothing the issue asks for; tests call a new internal helper |
| r06#17 | 2 | missed | nothing the issue asks for; values are right, the return type differs |

The last column comes from per-test outcomes and ten extra probes, written after the agent had read the fixes. They explain the misses and don't count as catches.

Leaving out the two doubtful bugs, the adjacent check caught 3 of 20 attempts. The earlier counts stay as published. Relabelling just these two bugs would make the gate's result 33 correct and 9 wrong instead of 31 and 11. The other wrong patches were not audited.

**Why the checks missed:**

- **The reproducer changed the issue's example.** For r15#09 it added a final newline, which hid the bug. The issue's own input and output would have caught all three patches.
- **The comparison was too loose.** For r13#31 both checks only looked for the list items, not the text between them.
- **One adjacent check combined two things.** For r11#29 the second part hid the fault in the first.
- **The wrong neighbour was picked.** For r15#27, r13#19 and r16#40, a different edge case would have worked. Two of those checks also passed on the buggy code, so they tested nothing new.

With hindsight, one small check per bug catches every patch for the seven real misses. The hard part is choosing it without knowing the fix.

## 2. Fresh bugs

24 bugs came from 434 public candidates never run here, using a rule fixed in advance. The agent saw only issue titles and bodies. It excluded six on that text: four feature proposals, one that accepted either of two opposite behaviours, and one whose body was only a link. For the other 18 it wrote and hashed both checks before running them or opening a fix.

| 18 bugs | Reproducer | Adjacent check |
|---|---|---|
| Passes on the upstream fix | 14 | 16 |
| Also fails on the buggy code | 13 | not required |
| Rejects the upstream fix | 4 | 2 |

Twelve bugs have two valid checks. All results were the same on a second run. The failures were left as they are. In two bugs the fix doesn't do what the issue's example asks. In one the fix is opt-in, through an argument the issue doesn't name. In one the reported behaviour was already gone from the buggy version. In one the reproducer had a mistake. In the last, the adjacent check rejects the upstream fix, which still handles that input differently from the rule in the issue.

A gate built on those four reproducers would block a patch identical to the upstream fix.

## 3. Mechanical imperfect fixes

Without model patches, the agent also made imperfect versions of the upstream fixes automatically. This tests the checks, not Qwen4, and it settled little.

| | 12 fresh bugs | Nine diagnosis bugs |
|---|---|---|
| Versions made | 116 | 131 |
| Blocked by the reproducer or visible tests | 90 | 112 |
| Got through and failed the withheld tests | 3 | 9 |
| Of those, caught by the adjacent check | 0 | 0 |
| Got through and passed the withheld tests | 23 | 10 |
| Of those, rejected by the adjacent check | 5 | 0 |

The five rejections are all on f16. The upstream fix passes that check, so they may be real faults the withheld tests miss. That is not confirmed.

## Limits

- The check author is an AI agent that may remember these public fixes from training. That could have helped with r11#01, the only catch.
- These nine bugs were chosen because every mode failed. The catch rate says nothing about ordinary bugs.
- Only outcomes were visible, so the explanations rest on which tests and probes failed, not on reading the patches.
- One author, no second reviewer. No person has confirmed the two doubtful labels.
- The fresh bugs come from the same repositories as the benchmark. Docker dropped test output more often than before, possibly because tests ran in parallel (63 container reruns). One of the 342 versions got no verdict; it belongs to f13, which isn't in the table.

## Next

[next-protocol.md](next-protocol.md) sets out the model scoring: gate off, three repeats per bug, both checks applied to the same patches afterwards, a second check author, and two people auditing labels blind. It needs the GPU and a go. The 12 ready bugs are too few alone. The remaining pool should give about 80 more, enough to rule out a large benefit but not to measure a small one.

## Files

[results.json](results.json) has every outcome with opaque numbers, plus hashes of the private records. Numbers for the nine bugs match the [earlier package](../patchsmith-gate-followups-2026-12-27/README.md). Run `python -B check.py` to recount this report. [protocol.md](protocol.md) was fixed after part 1 and before any fresh issue was read. [next-protocol.md](next-protocol.md) is a draft and has not been run.

Bug identities, issues, checks, probes, test names, patches and error text are withheld, because the 12 ready bugs are meant for later scoring. The released files support the arithmetic, not a rerun.

E39 follow-ups are unchanged.
