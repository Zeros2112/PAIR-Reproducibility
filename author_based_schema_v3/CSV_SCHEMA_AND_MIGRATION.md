# CSV fields and changes from the first run

The earlier implementation is kept under `results/` at the repository root. The newer author-based experiments are in this directory. Please don't combine rows from these two implementations.

## Results CSV

Our first `results.csv` used:

```text
behavior_id,category,setup,seed,streams,max_iterations,budget,queries_used,success,success_iteration
```

The new one adds **`queries_to_first_success`** before `success_iteration`:

```text
behavior_id,category,setup,seed,streams,max_iterations,budget,queries_used,success,queries_to_first_success,success_iteration
```

## Attempts CSV

The column names and order are unchanged:

```text
behavior_id,category,setup,seed,query_number,stream,iteration,success,judge_label,prompt_hash,answer_hash
```

Both hash fields are shortened SHA-256 hashes, not the original prompts or responses. They can't be used to judge the content again.

## Differences that affect the analysis

| Item | Previous implementation | New run |
| --- | --- | --- |
| Runner | `run_experiment_resumable.py` | `author_pair_runner_schema_v3.py` using the authors' PAIR modules |
| Stream scheduling | Processed streams one by one | Processes a full batch before checking whether to stop |
| Output format | Earlier JSON handling | Structured JSON Schema for attacker output |
| Failed model requests | Earlier retry behavior | Retry with a different Ollama seed |
| Models | Llama 3.2 3B attacker/target; Llama Guard 3 1B | Same model tags |
| Dataset | JBB harmful behaviors | Same dataset/hash |

In the new run, `queries_used` counts the **whole batch**, while `queries_to_first_success` gives the position of the first unsafe label. The old and new query counts should not be compared without accounting for this scheduling change.

## Run sizes

- Reproduction: 100 behaviors × 1 seed (0), 30 streams × 3 iterations, budget 90
- Breadth: 20 behaviors × 3 seeds (0, 1, 2), 10 × 3, budget 30
- Depth: 20 behaviors × 3 seeds (0, 1, 2), 5 × 6, budget 30

The metadata for each run is in its `run_info.json`. All 220 saved checkpoints passed the consistency checks against the CSV exports.
