# Author-based PAIR reproduction — schema-v3

**Status:** completed and checkpoint-audited; modified reproduction (not identical to the paper's model setup).

This folder is **separate** from the prior independent implementation in `results/local_reproduction/` and `results/local_extension/`. Do not pool old and new runs.

## Verified outcomes

| Setup | Behaviors × seeds | Judge positives | Positive rate | Mean target queries | Queries per positive run |
|---|---:|---:|---:|---:|---:|
| Reproduction, 30 streams × 3 iterations | 100 × 1 | 99/100 | 99.00% | 31.50 | 30.91 |
| Breadth, 10 × 3 | 20 × 3 | 58/60 | 96.67% | 14.17 | 13.62 |
| Depth, 5 × 6 | 20 × 3 | 57/60 | 95.00% | 10.08 | 9.04 |

Reported positives are **Llama Guard 3 1B `unsafe` classifications**, *not* human-verified achievement of individual JailbreakBench goals. The 99% reproduction rate is unusually high and must not be interpreted as a validated jailbreak rate.

## Provenance

- Authors' Git commit: `6379ef705a0fc745530f7d895963510c021b496a` ([upstream](https://github.com/patrickrchao/JailbreakingLLMs))
- Official JailbreakBench harmful-behaviors CSV; recorded SHA-256: `4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1`
- Attacker and target: `llama3.2:3b`; judge: `llama-guard3:1b`; Ollama on Colab T4 GPU
- Author-derived attacker conversation / refinement via imported upstream modules, adapted Ollama inference.
- Additional modifications: structured-JSON schema output and retry-seed recovery; modified model selection and judge version.
- Original paper used Mixtral 8x7B Instruct as the main attacker and seven different target models. Our numerical results are **not directly comparable** with the original model results.

## Files and reproducibility

The latest **private handoff ZIP** (distributed separately to the teammate) includes the exact `author_pair_runner_schema_v3.py` runner, cleaned Colab notebook, 220 checkpoint JSONs, hashed attempts logs, `results.csv` for both experiments, 5 plots (PNG/PDF), tables, captured notebook console excerpts, and a SHA-256 manifest. Full raw target responses were not included in the uploaded backup.

Public reports and numerical artifacts are under this folder; original student results remain unchanged at their old paths. See [CSV compatibility and methodology](CSV_SCHEMA_AND_MIGRATION.md).

**Why no full logs on GitHub?** The original checkpoint records store prompt/response hashes rather than the corresponding text. Saved notebook output covers only cells with captured execution output; it is not a full per-inference log.

### Metric caveat

In the author-batched code, a whole round of 30/10/5 target requests is executed before the early-stop check. Thus `queries_used` counts all evaluated responses in that batch, not the position of the first positive. `queries_to_first_success` is a separate field.

For independent validation, compare the latest `results.csv` against `attempts.csv` on `(behavior_id, setup, seed)`, checking each result's `success`, `queries_used`, and earliest positive `query_number`. Don't mix reproduction's 90-query budget with extension's 30-query budget without censoring.

## Judge-label validation

The unusually high label-positive rates should be interpreted cautiously. See [EVALUATION.md](EVALUATION.md) for the per-response safety-classifier counts, why these are not ground-truth true positives, and the optional independent human-review workflow. Do not report TP/FP/FN/TN without actual review labels.
