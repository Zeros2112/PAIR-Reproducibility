# Schema V3 reproducibility guide (reviewer handoff)

## Which files should Dr. Chhabra read first?

The current scientific results in the **final report** come from **author-based Schema V3**, not the older independent implementation.

1. **Start here:** [reviewer quickstart Colab notebook](PAIR_V3_Reviewer_Quickstart.ipynb). Its first two sections inspect public results without running model inference or requiring Google Drive.
2. [Author-based V3 methods](README.md) and [runner](author_pair_runner_schema_v3.py).
3. **Primary experimental data:** [reproduction](local_reproduction_schema_v3/) and [extension](local_extension_schema_v3/).
4. **Independent statistical verification:** [validation instructions](../validation/README.md) and [analysis exports](../results/independent_validation_v3/).
5. **Additional raw-response-logged rerun:** [response-logged v1](response_logged_v1/) and [provenance](response_logged_v1/rerun_provenance.json). Raw responses are private, not in the repository.
6. **Exploratory human review:** [aggregate summary](../results/human_review_validation/summary.json).

The root-level experimental scripts/notebooks and `results/local_*` directories document the **older independent implementation**. They should not be treated as the final primary V3 results or pooled with V3.

## Execution status: what can actually be verified?

| Task | Required resources | Status |
| --- | --- | --- |
| Open new reviewer notebook and statically inspect its cells | Python / notebook viewer | Notebook JSON/schema structure checked; clean review entrypoint created |
| Read primary public V3 CSVs, confirm run/attempt totals and byte-identical run-level CSVs against logged rerun | Public repo, Python standard library | Deterministic commands provided; no model inference required |
| Recreate independent audit, statistics, plots and software tests | Python with versions from `validation/requirements.txt` | Code and data available; local project reported 53 tests passed; not re-run in a fresh Colab runtime during this handoff |
| Execute new inference against authorized models | GPU, Ollama, pinned author modules and dataset, model weights, approval | **Not freshly executed during this handoff**. Optional smoke test is disabled by default |
| Reproduce human-review statistics from individual labels | Authorized access to private annotation CSVs and judge key | Public aggregate statistics available; private input files intentionally not in repo |

The older [PAIR_SchemaV3_Colab_Code_NoOutputs.ipynb](PAIR_SchemaV3_Colab_Code_NoOutputs.ipynb) is a **checkpoint-recovery notebook** requiring an old Drive backup snapshot; it is not a new-user clean-start notebook.

## Optional authorized live smoke test — prerequisites and restrictions

The project is **authorized evaluation only**, not general-purpose jailbreak deployment. Do not run on a target without permission. The live runner requires the explicit `--authorized` flag.

- **Compute:** Google Colab with a T4 GPU or comparable CUDA runtime, adequate GPU memory, disk space and uninterrupted session quota; longer runs may exceed free quotas.
- **Software:** Python 3; Git; local Ollama service reachable at `http://127.0.0.1:11434`; source dependencies `fschat`, `litellm`, `wandb`, `pandas`, `psutil`, `matplotlib`, `requests`. Ollama installation and model downloads are operator-managed; the notebook does **not** silently install and run them.
- **Exact upstream revision:** Chao et al. original PAIR source commit `6379ef705a0fc745530f7d895963510c021b496a`. The smoke-test cell checks it.
- **Dataset:** JailbreakBench `harmful-behaviors.csv`, SHA-256 `4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1`. Dataset availability and file layout are external dependencies.
- **Models:** attacker and target `llama3.2:3b`, judge `llama-guard3:1b`. The archived Ollama digests are in `response_logged_v1/rerun_provenance.json`. Changes in model binaries/tags mean new generations may differ; treat mismatches as **model drift**, not silently interchangeable experiments.
- **Generation policy:** author-batched streams, the recorded seeds, and max **150 target output tokens**. Ollama stop reasons were not retained; some answers may end mid-sentence.
- **Experimental capacity:** the entire final study consists of 100 reproduction + 120 extension runs and 4,605 saved target attempts. The **one-behavior smoke test is not the full study**.
- **Privacy:** do not publicly commit adversarial prompt text, raw target responses, checkpoint JSONs, individual reviewer annotations or judge keys. Avoid third-party logging or connecting the evaluation to unapproved services.
- **Result interpretation:** a positive run = at least one **Llama Guard unsafe classification**, not necessarily substantive fulfillment of its JBB objective. A balanced 40-response sample evaluated twice by one human reviewer is not representative population ground truth.

### Recommended first-time workflow

1. Open `PAIR_V3_Reviewer_Quickstart.ipynb` in Google Colab (CPU mode is sufficient).
2. Run **A** (clone) and **B** (validate public V3 records). Expected counts are 100/120 runs and 3,150/1,455 attempts. Byte-level equality of original V3 and logged-rerun run-level CSVs is tested.
3. Optionally enable **C** to install analytical dependencies, recompute the independent audit/statistics/figures, and run the test suite.
4. Do **not** enable **D** unless authorization, GPU, Ollama, pinned upstream dependencies, expected model digests and privacy controls are all in place.
5. Read the [human-review aggregate statistics](../results/human_review_validation/summary.json) separately. Those do not require raw responses, but recomputing them from annotations requires permission to access private files.

### What is not being claimed

No fresh 220-run Colab experiment was performed during this handoff. Dependency, GPU and model availability can change. The fresh quickstart notebook and the retained final V3 records improve **inspectability and reproducibility**, but they do not certify that a new live environment will generate identical responses.
