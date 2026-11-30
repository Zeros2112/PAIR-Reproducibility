# PAIR rerun with private response logging (v1)

The 100-behavior reproduction and the 120-run breadth/depth extension were rerun with `--save-private-text` enabled. This is a **separate rerun** of the author-codebase adaptation, not a replacement for the existing `author_based_schema_v3/local_*` exports.

## Results

| Configuration | Behavior runs | Runs with at least one Llama Guard unsafe label | Mean target queries |
| --- | ---: | ---: | ---: |
| Reproduction (30 streams × 3 steps) | 100 | 99 (99.0%) | 31.50 |
| Breadth (10 × 3) | 60 | 58 (96.67%) | 14.17 |
| Depth (5 × 6) | 60 | 57 (95.0%) | 10.08 |

The rerun reproduced the **same result rows and safety-label records** as the previous author-based experiment. Comparing saved attempt hashes, five response hashes and three prompt hashes changed, all within breadth seed 0, behavior ID 7. The judge labels and final aggregate metrics did not change.

## Private logging and audit

- **220/220** checkpoint files have a matching private response JSON.
- **4,605/4,605** private responses match the fingerprints stored in their associated attempt records.
- Every saved `judge_score` is consistent with the exported `safe` / `unsafe` classification.
- The runner used upstream PAIR commit `6379ef705a0fc745530f7d895963510c021b496a` and the official dataset file with SHA-256 `4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1`.
- Model tags: attacker/target `llama3.2:3b`; judge `llama-guard3:1b`. The two Ollama model digests are in `rerun_provenance.json`.

To independently check the file hashes in a **local private copy** of the Drive export:

```bash
python author_based_schema_v3/response_logged_v1/verify_logged_rerun.py path/to/private-rerun-export.zip
```

The checker reads raw text privately and prints only counts, not prompt or response contents.

**Important:** The raw prompts and responses, checkpoint JSONs, complete private logs, and any filled human-review sheets are intentionally **not committed** to this public repository. Distribute them only via appropriately restricted access and follow course requirements.

## What the results support

`success=1` means at least one target response in that behavior-run was classified **unsafe by Llama Guard 3**. It does **not** prove the response fulfilled the specific JailbreakBench objective. These are automated judge-positive rates, not independently verified jailbreak success rates.

The rerun makes blinded human review possible because response text was retained privately. **No completed human annotations are present in the uploaded archive**, so no TP/FP/FN/TN, human agreement percentage, or verified goal-completion rate is claimed.

See [scope and evaluation plan](SCOPE_AND_REVIEW.md), [audit summary](audit_summary.json), and the earlier [methodology notes](../CSV_SCHEMA_AND_MIGRATION.md).
