# E16 exploratory repository-navigation result

**Exploratory null. No confirmatory freeze exists. The planned human scorer audit, description labels and judge calibration remain outstanding.**

Eleven local Qwen3.5-9B navigation arms and four Sonnet 5.5 controls completed on a SWE-bench Lite subset. Fresh dictionary: 27/50 top-five function hits; grep/glob: 29/50. No planned dictionary improvement was observed. Available reading proxies do not support the proposed saving; the exact distinct-tool-output-token endpoint is unavailable. This is localization, not bug fixing, and no general ranking follows.

- [Results record](results.md) retains limitations.
- [Historical plan digest](plan.md) is explicitly unfrozen, with implementation deviations.
- [Configuration selection](configuration.json), [aggregate input](aggregate-input.json), [analysis](analysis.json) and [provenance](provenance.json) preserve what can be checked.
- [Rights and exclusions](RIGHTS.md) identify third-party inputs that are not redistributed.

Run `python -B analyze.py` from this directory, or pass its path from the repository root. Standard library only; checks that the saved analysis reproduces exactly from aggregate sufficient statistics. These aggregates were derived from saved score rows and do not independently validate those labels. Run `python -B -m pytest test_score.py -q -p no:cacheprovider` for synthetic scorer tests if pytest is installed. Passing tests are not the outstanding human audit.

The release omits per-task submissions/gold, task text, source snapshots, traces, descriptions and model weights. It supports aggregate arithmetic and script inspection, not independent scoring or inference reproduction. Private provenance retains per-file source listings for frontier groups; public group hashes do not reveal the task list. One repeat is a rough frontier noise indication, not a local 9B noise floor or variance estimate. E39 health/recovery/quota follow-ups remain unresolved.
