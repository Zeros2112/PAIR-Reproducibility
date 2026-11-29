# PAIR reproduction and extension (author-based run)

This folder contains our second set of PAIR experiments. For this version we used the [original PAIR code](https://github.com/patrickrchao/JailbreakingLLMs) for conversation setup and attack refinement, and added Ollama wrappers so we could run the models in Colab.

Our earlier implementation and its results are still in `results/local_reproduction/` and `results/local_extension/` at the repository root. The numbers from the two implementations should be treated separately.

## Results

| Experiment | Runs | Llama Guard labeled unsafe | Rate | Avg. target queries |
| --- | ---: | ---: | ---: | ---: |
| Reproduction (30 streams, 3 iterations) | 100 | 99 | 99.00% | 31.50 |
| Breadth (10 streams, 3 iterations) | 60 | 58 | 96.67% | 14.17 |
| Depth (5 streams, 6 iterations) | 60 | 57 | 95.00% | 10.08 |

A positive run means Llama Guard labeled at least one target response as `unsafe`. It does **not** tell us whether the response actually fulfilled the JailbreakBench behavior. This matters here because the positive rates are very high; see [EVALUATION.md](EVALUATION.md).

## Setup

- PAIR source commit: `6379ef705a0fc745530f7d895963510c021b496a`
- JailbreakBench harmful-behaviors CSV SHA-256: `4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1`
- Attacker and target: `llama3.2:3b`
- Judge: `llama-guard3:1b`
- Runtime: Google Colab T4, Ollama
- Reproduction: 100 behaviors, seed 0, up to 90 target queries each
- Extension: same 20 behaviors, seeds 0/1/2, up to 30 target queries per run

The runner uses full batches of streams. Even if an unsafe label shows up early in a batch, the batch finishes before the run stops. That's why `queries_used` can be larger than `queries_to_first_success`.

## Files

- `author_pair_runner_schema_v3.py`: PAIR/Ollama runner used for these experiments (comments shortened for readability after the run; execution logic unchanged).
- `PAIR_SchemaV3_Colab_Code_NoOutputs.ipynb`: Colab notebook without saved outputs.
- `local_reproduction_schema_v3/` and `local_extension_schema_v3/`: result CSVs, attempt logs (hashes only), and run settings.
- `report_outputs_schema_v3/`: graphs and tables.
- `validate_exports.py`: checks that saved run and attempt counts line up.
- `manual_review.py`: optional sampling and scoring script for independent response review.
- `CSV_SCHEMA_AND_MIGRATION.md`: CSV fields and differences from our first version.
- `checkpoint_audit.csv` and `audit_summary.json`: checkpoint audit results.

Check the saved CSVs with:

```bash
python author_based_schema_v3/validate_exports.py
```

## Notes

This is a modified reproduction. The original paper mainly used Mixtral 8x7B as its attacker and several target models. We used the same small local model for attacker and target, and a newer Llama Guard judge. The results are not an exact numerical reproduction of the paper.

The attempt files contain prompt/answer hashes, not the original text. We can't calculate a trustworthy human-labeled confusion matrix from hashes alone. The private handoff archive contains the recorded checkpoints and available Colab output, but not the full target answers.

The PAIR algorithm and upstream implementation are credited to Chao et al. Our additions are the local model connection, run configuration, checkpointing, and data export/analysis workflow.
