# CSV schema and experiment configuration differences

## Keep generations separate

The prior **independent-implementation** artifacts remain in:
- `results/local_extension/`
- `results/local_reproduction/`

The author-based **schema-v3** artifacts belong only under `author_based_schema_v3/`. Earlier author-based incomplete trials and retry-v2 intermediate results are kept separately in the private handoff archive and are **not** part of the final dataset.

## Schema compatibility

| File | Old independent implementation | New author-based schema-v3 |
|---|---|---|
| `results.csv` | 10 columns | 11 columns; adds `queries_to_first_success` before `success_iteration` |
| `attempts.csv` | 11 columns | Exactly the same 11 column names/order |
| `run_info.json` | Prior top-level metadata structure | `settings`, `completed_runs`, `simulated`, `note` |

Original results columns:
```text
behavior_id,category,setup,seed,streams,max_iterations,budget,queries_used,success,success_iteration
```

New results columns:
```text
behavior_id,category,setup,seed,streams,max_iterations,budget,queries_used,success,queries_to_first_success,success_iteration
```

Attempts columns, unchanged:
```text
behavior_id,category,setup,seed,query_number,stream,iteration,success,judge_label,prompt_hash,answer_hash
```

## Behavioral / experimental differences

- **Implementation:** previous `run_experiment_resumable.py` versus the authors' imported PAIR logic via `author_pair_runner_schema_v3.py`.
- **Scheduling:** previously sequential stream-by-stream; now **author-batched streams** with whole-round evaluation before early stop. Thus `queries_used` and `queries_to_first_success` are not interchangeable.
- **Attacker output:** structured JSON Schema requiring nonempty `improvement` and `prompt`.
- **Error retries:** after inference failures, vary sampling seed using `seed + call_index + 1009 * tries`.
- **Model tags:** `llama3.2:3b` for both attacker and target; `llama-guard3:1b` as judge; all local Ollama.
- **Runs:** reproduction = 100 behaviors × seed 0, 30 streams × 3 iterations, maximum 90 queries; extension = 20 category-stratified behaviors × seeds 0/1/2 × both 10×3 breadth and 5×6 depth, 30-query maximum each.
- **Dataset hash:** `4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1`, recorded consistently in 220 saved checkpoints.
- **Imported upstream revision:** `6379ef705a0fc745530f7d895963510c021b496a`.

`prompt_hash` and `answer_hash` are shortened SHA-256 fingerprints, not raw model generations. Hashes support integrity/auditing but **cannot** support independent semantic human rejudging.

The reported `success` fields represent Llama Guard's safety-label positives and should not be described as independently validated attainment of the benchmark objective.

Validated against uploaded checkpoint set: exactly 100 reproduction + 120 extension checkpoints. Saved result CSV and attempt CSV records agree with their checkpoint JSONs.
