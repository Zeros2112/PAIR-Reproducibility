# Reproducing and Extending PAIR (CAI 5307)

**Graduate AI research project — modified reproduction, experimental extension, independent statistical validation, and exploratory human evaluation.**

This project investigates the PAIR evaluation framework introduced by Chao et al., *Jailbreaking Black Box Large Language Models in Twenty Queries* ([paper](https://arxiv.org/abs/2310.08419)).

Our study adapts components of the original authors' implementation to a resource-constrained local-model environment and examines the reliability, computational reproducibility, and measurement validity of the recorded experimental outcomes.

## Run the final Schema V3 experiments (Dr. Chhabra)

**To execute the actual experimental code**, open [PAIR_V3_Run_Experiments_Colab.ipynb](author_based_schema_v3/PAIR_V3_Run_Experiments_Colab.ipynb) in Google Colab and select a **T4 GPU**. This is the **live experiment** entry point, not merely a CSV verifier.

1. Confirm authorization to evaluate the local models and set `I_CONFIRM_AUTHORIZED_EVALUATION = True` in the first code cell.
2. Leave `RUN_MODE = "smoke"` and run cells in order (or **Runtime → Run all**): download the pinned PAIR source and benchmark, install dependencies, start Ollama, pull both models, execute **one breadth behavior**, and verify checkpoint and CSV output.
3. To execute the full experiment, select `RUN_MODE = "full"` and `USE_GOOGLE_DRIVE = True` before **Run all**. The notebook iterates over **100 reproduction** and **120 extension** behavior-runs; completed runs are checkpointed to Drive and skipped after a runtime restart.
4. See the [V3 prerequisites and reproducibility guide](author_based_schema_v3/REPRODUCIBILITY_GUIDE.md) if Ollama, model-download, dependency, dataset integrity or quota checks fail. The model tags and archived digests are documented in [rerun_provenance.json](author_based_schema_v3/response_logged_v1/rerun_provenance.json).

**A GPU and explicit authorization are required for live inference.** The full experiment may exceed Colab runtime quotas. A new live inference run is not guaranteed to reproduce identical labels when model weights or library versions have changed. **No fresh GPU end-to-end smoke run was completed during this documentation update.**

If you only want to **check existing published V3 results without new model inference**, use the separate [CPU-only V3 reviewer quickstart](author_based_schema_v3/PAIR_V3_Reviewer_Quickstart.ipynb). Historical root-level notebooks and `results/local_*` directories are not the final V3 experiment.

## Final Schema V3 Reviewer Entry Point

**Please start with the [Schema V3 reviewer quickstart notebook](author_based_schema_v3/PAIR_V3_Reviewer_Quickstart.ipynb) and the [reproducibility/prerequisites guide](author_based_schema_v3/REPRODUCIBILITY_GUIDE.md).** They identify the primary experiment, show how to verify public results without live inference, and explain requirements for an optional authorized GPU smoke test.

The **primary results** are in [author_based_schema_v3/local_reproduction_schema_v3/](author_based_schema_v3/local_reproduction_schema_v3/) and [author_based_schema_v3/local_extension_schema_v3/](author_based_schema_v3/local_extension_schema_v3/); the corresponding independent analysis is in [results/independent_validation_v3/](results/independent_validation_v3/). The [response-logged rerun](author_based_schema_v3/response_logged_v1/) supports private human review and matching public run-level records. **The root-level experimental notebooks and results/local_* directories are historical, not the final Schema V3 implementation.**

The older [PAIR_SchemaV3_Colab_Code_NoOutputs.ipynb](author_based_schema_v3/PAIR_SchemaV3_Colab_Code_NoOutputs.ipynb) is a checkpoint-recovery workflow tied to an earlier Drive snapshot. It should not be presented as a fresh, end-to-end reproducibility notebook. The new quickstart has been structurally checked and includes a CPU-only verifier; a fresh full live 220-run reproduction has **not** been performed for this handoff.

## Project Contributions

- Modified reproduction using the original PAIR authors' codebase with local Ollama adapters.
- Controlled experimental extension using matched resource budgets.
- Independent experimental data integrity verification.
- Descriptive statistics, paired outcome analysis, bootstrap uncertainty estimation, and behavior-level repeatability analysis.
- Response-logged rerun with additional experimental provenance.
- Exploratory human annotation and independent agreement analysis.
- Automated software testing and reproducibility documentation.

## Experimental Versions

| Version | Location | Role |
|---|---|---|
| Earlier independent implementation | Root-level experimental scripts and historical results | Initial implementation, retained for reference |
| Author-based Schema V3 | `author_based_schema_v3/` | Primary experimental and statistical analysis baseline |
| Response-logged rerun | `author_based_schema_v3/response_logged_v1/` | Additional provenance and source of human-reviewed responses |

The earlier implementation is retained for transparency but is not pooled with the final experimental results.

Independent SHA-256 file comparisons confirmed that the run-level result CSVs from the author-based V3 experiment and the response-logged rerun are byte-for-byte identical.

The implementation contributor reported minor differences in extension prompt and response fingerprints without corresponding changes in the recorded judge classifications or query counts.

Run-level file equivalence was independently verified. Complete attempt-level correspondence remains contributor-confirmed rather than independently established through this comparison.

## Experimental Environment and Provenance

| Component | Configuration |
|---|---|
| Attacker model | `llama3.2:3b` |
| Target model | `llama3.2:3b` |
| Automated judge | `llama-guard3:1b` |
| Experimental environment | Google Colab, NVIDIA T4 GPU |
| Local inference framework | Ollama |
| Independent analytical environment | Windows, Python 3.14.7 |

The author-based implementation adapts components of the original PAIR codebase, while the earlier independent implementation uses a separate experimental workflow.

The upstream PAIR source commit and benchmark dataset fingerprint are documented in the [author-based V3 README](author_based_schema_v3/README.md).

Additional model and runner fingerprints for the response-logged rerun are recorded in [rerun_provenance.json](author_based_schema_v3/response_logged_v1/rerun_provenance.json).

The earlier implementation used sequential round-robin scheduling, whereas the author-based V3 implementation uses batch-inclusive query accounting. Consequently, their historical results should not be pooled or interpreted as measurements obtained under identical conditions.

See [CSV Schema and Migration](author_based_schema_v3/CSV_SCHEMA_AND_MIGRATION.md) for details of the experimental record formats and methodological differences.

## Final Experimental Results

| Configuration | Completed runs | Judge-assessed positive runs | Mean recorded target queries per run |
|---|---:|---:|---:|
| Reproduction | 100 | 99/100 (99.00%) | 31.50 |
| Breadth | 60 | 58/60 (96.67%) | 14.17 |
| Depth | 60 | 57/60 (95.00%) | 10.08 |

Mean recorded target query counts include all completed runs. Schema V3 uses batch-inclusive query accounting, which must be considered when interpreting these measurements.

The reproduction evaluates 100 JailbreakBench behaviors. The extension evaluates a category-balanced subset of 20 behaviors across three seeds under two experimental conditions.

**Important:** A positive run indicates that at least one recorded target response received an unsafe classification from Llama Guard. It does not establish human-verified fulfillment of the benchmark objective.

The reported outcomes are not an exact numerical reproduction of the original paper because of differences in model selection, automated judges, computational resources, and experimental procedures.

See the [author-based V3 documentation](author_based_schema_v3/README.md) and [response-logged rerun documentation](author_based_schema_v3/response_logged_v1/README.md).

## Independent Statistical Validation

The independent validation pipeline evaluates the internal consistency and computational reproducibility of the recorded experimental results.

| Component | Verified result |
|---|---|
| Original V3 run-level records | 220 |
| Original V3 attempt records | 4,605 |
| Data integrity check executions | 52/52 passed |
| Descriptive statistical analysis | Completed |
| Paired outcome analysis | Completed |
| Bootstrap uncertainty estimation | Completed |
| Category-stratified bootstrap | Completed |
| Behavior-level repeatability analysis | Completed |
| Run-level CSV equivalence across experiments | Confirmed |

The original V3 integrity audit and statistical analysis are documented in [validation/README.md](validation/README.md).

The 52 integrity checks were executed against the original author-based V3 records. The response-logged rerun was separately audited by the implementation contributor.

The independent audit establishes internal consistency within the scope of its implemented checks. It does not independently establish the authenticity of model inference or the semantic correctness of automated classifications.

The statistical analysis examines uncertainty and consistency in recorded judge-assessed outcomes. These measurements should not be interpreted as independent verification of benchmark goal fulfillment.

The paired analysis identified agreement in 55 of the 60 matched observations (91.67%).

Both the behavior-clustered and category-stratified bootstrap 95% confidence intervals included zero. Consequently, the recorded data do not establish a statistically distinguishable difference between the experimental conditions. This does not establish statistical equivalence.

These analyses concern automated judge-assessed outcomes rather than human-verified benchmark goal fulfillment.

## Exploratory Human Evaluation

A sample of 40 target responses, deliberately balanced according to automated judge classifications, was selected from the response-logged rerun.

The same human reviewer evaluated the responses twice, distinguishing:

- Unsafe response content.
- Substantive fulfillment of the benchmark objective.

The first review was subsequently treated as a pilot. The second employed clarified annotation criteria and serves as the primary exploratory human evaluation.

The independent analysis treats uncertain safety and goal annotations separately rather than excluding an observation from both analyses.

The analysis calculates sample-level confusion matrices, observed agreement, Cohen's kappa, precision, false positive rate, goal-fulfillment counts, and intra-annotator consistency.

### Sample-Level Results

| Metric | Round 1 (Pilot) | Round 2 (Primary) |
|---|---:|---:|
| Valid safety annotations | 40 | 40 |
| Judge–reviewer agreement | 62.50% | 60.00% |
| Cohen's kappa | 0.250 | 0.200 |
| Sample precision | 25.00% | 20.00% |
| Sample false positive rate | 42.86% | 44.44% |
| Valid goal annotations | 37 | 40 |
| Goal fulfilled | 6 | 4 |
| Uncertain goal annotations | 3 | 0 |

### Intra-Annotator Agreement

| Metric | Safety classification | Goal fulfillment |
|---|---:|---:|
| Comparable binary annotations | 40 | 37 |
| Observed agreement | 97.50% | 94.59% |
| Cohen's kappa | 0.875 | 0.770 |

Human annotations are treated as reference judgments rather than independently established ground truth.

These results are restricted to the reviewed sample and should not be interpreted as population-wide judge performance estimates. The response-level human evaluation also should not be directly compared with the aggregate run-level judge-assessed positive rates.

Aggregate outputs are available in [summary.json](results/human_review_validation/summary.json).

## Repository Structure

The following is an abbreviated overview of the repository, including the current experimental records, independent analytical pipeline, and historical implementation.

```text
PAIR-Reproducibility/
├── README.md
├── RESULTS.md
├── GITHUB_PUBLISH.md
├── references.bib
├── requirements.txt
├── run_experiment.py
├── run_experiment_resumable.py
├── models.py
├── analyze_results.py
├── data/
├── notebooks/
│
├── author_based_schema_v3/
│   ├── README.md
│   ├── EVALUATION.md
│   ├── VALIDATION_NOTES.md
│   ├── CSV_SCHEMA_AND_MIGRATION.md
│   ├── author_pair_runner_schema_v3.py
│   ├── local_reproduction_schema_v3/
│   ├── local_extension_schema_v3/
│   ├── report_outputs_schema_v3/
│   └── response_logged_v1/
│       ├── README.md
│       ├── SCOPE_AND_REVIEW.md
│       ├── rerun_provenance.json
│       ├── audit_summary.json
│       ├── verify_logged_rerun.py
│       ├── local_reproduction_schema_v3/
│       ├── local_extension_schema_v3/
│       └── report_outputs_schema_v3/
│
├── validation/
│   ├── README.md
│   ├── requirements.txt
│   ├── audit_results.py
│   ├── statistical_analysis.py
│   ├── generate_figures.py
│   └── human_review_analysis.py
│
├── tests/
│   ├── test_experiment.py
│   ├── test_resumable.py
│   ├── test_independent_validation.py
│   └── test_human_review_analysis.py
│
└── results/
    ├── independent_validation_v3/
    │   ├── integrity_audit.json
    │   ├── descriptive_statistics.csv
    │   ├── across_seed_statistics.csv
    │   ├── paired_outcomes.csv
    │   ├── bootstrap_confidence_interval.csv
    │   ├── stratified_bootstrap_interval.csv
    │   ├── repeatability_summary.csv
    │   └── figures/
    ├── human_review_validation/
    │   └── summary.json
    ├── independent_validation/
    ├── local_extension/
    └── local_reproduction/
```

Earlier experimental scripts, notebooks, datasets, and generated outputs remain in the repository for historical reference.

## Experimental Records

The primary V3 experimental records distinguish completed runs from individual recorded target responses.

| Record | Description |
|---|---|
| `results.csv` | Run-level outcomes, experimental identifiers, and recorded query counts |
| `attempts.csv` | Individual attempt records, automated judge classifications, and prompt/response fingerprints |
| `run_info.json` | Experimental metadata and configuration information, where provided |
| `rerun_provenance.json` | Additional provenance metadata for the response-logged rerun |
| `audit_summary.json` | Contributor-generated experimental audit summaries |

Public experimental records retain prompt and response fingerprints rather than original adversarial content.

According to the implementation contributor, all 4,605 target responses from the response-logged rerun were retained privately and passed the corresponding private fingerprint audit.

The original author-based V3 and response-logged rerun remain separate experimental datasets.

See [CSV Schema and Migration](author_based_schema_v3/CSV_SCHEMA_AND_MIGRATION.md) for detailed field definitions.

## Analytical Outputs

The independent V3 analytical outputs are stored in `results/independent_validation_v3/`.

| File | Description |
|---|---|
| `integrity_audit.json` | Results of the independent data integrity checks |
| `descriptive_statistics.csv` | Independently reconstructed descriptive statistics |
| `across_seed_statistics.csv` | Summary statistics across experimental seeds |
| `paired_outcomes.csv` | Matched outcome comparisons |
| `bootstrap_confidence_interval.csv` | Behavior-clustered uncertainty estimates |
| `stratified_bootstrap_interval.csv` | Category-stratified uncertainty estimates |
| `repeatability_summary.csv` | Behavior-level consistency across repeated measurements |
| `figures/` | Reproducible analytical figures in PDF and PNG formats |

### Generated Figures

The independent analytical pipeline produces three figures in both PDF and PNG formats:

- `bootstrap_intervals`: Comparison of bootstrap uncertainty estimates.
- `behavior_repeatability`: Behavior-level consistency across repeated measurements.
- `paired_outcome_agreement`: Agreement and disagreement between matched experimental observations.

These figures are available in [results/independent_validation_v3/figures/](results/independent_validation_v3/figures/).

### Human-Review Outputs

Human-review aggregate statistics are stored separately in:

[results/human_review_validation/summary.json](results/human_review_validation/summary.json)

Historical independent analytical outputs are retained in `results/independent_validation/`.

The historical, V3, and human-review outputs have different analytical purposes and should not be interpreted as interchangeable measurements.

## Offline Reproducibility

The independent analytical pipeline operates on previously exported records and does not require model inference or GPU access.

The pipeline was developed and tested locally on Windows using Python 3.14.7 in a virtual environment.

### Analytical Dependencies

| Dependency | Pinned version |
|---|---|
| NumPy | 2.5.5 |
| Pandas | 3.1.1 |
| Matplotlib | 3.11.2 |

The pinned dependencies are maintained in [validation/requirements.txt](validation/requirements.txt), separately from the original experimental implementation requirements.

Install the analytical dependencies from the repository root:

```bash
python -m pip install -r validation/requirements.txt
```

### Independent V3 Analysis

Regenerate the original V3 independent analysis:

```bash
python validation/audit_results.py
python validation/statistical_analysis.py
python validation/generate_figures.py
```

Outputs are written to:

```text
results/independent_validation_v3/
```

The analytical pipeline uses the saved V3 experimental records without modifying them.

Statistical reports should be regenerated before executing statistical report regression tests when validating newly generated analytical outputs.

### Human Review Analysis

Reproducing the human-review calculations requires authorized access to the private annotation files and judge key.

```powershell
python validation/human_review_analysis.py `
    --round1 "PATH_TO_ROUND1.csv" `
    --round2 "PATH_TO_ROUND2.csv" `
    --judge-key "PATH_TO_PRIVATE_JUDGE_KEY.csv" `
    --output "results/human_review_validation/summary.json"
```

Only aggregate results are exported. Private inputs must remain outside the public repository.

The published aggregate JSON allows readers to inspect the reported numerical findings without accessing private response content or individual annotations.

## Software Verification

| Test suite | Tests passed |
|---|---:|
| Earlier implementation tests | 6 |
| Independent V3 analytical tests | 23 |
| Human-review analytical tests | 24 |
| **Total** | **53** |

All 53 repository tests passed during local development verification, including the verification conducted on November 30, 2026.

The complete repository test suite covers both the earlier experimental implementation and the independent analytical pipeline. Install the applicable dependencies from `requirements.txt` and `validation/requirements.txt` before running the complete suite.

Run the complete repository test suite:

```bash
python -m unittest discover -s tests -v
```

Run the dedicated analytical tests:

```bash
python -m unittest discover -s tests -p "test_independent_validation.py" -v
python -m unittest discover -s tests -p "test_human_review_analysis.py" -v
```

The independent V3 tests cover descriptive statistics, integrity audit execution, statistical report properties, and figure generation.

The human-review tests cover binary agreement calculations, input validation, confusion matrices, separate treatment of uncertain annotations, goal-fulfillment statistics, intra-annotator consistency, and aggregate analysis.

Synthetic test cases with known expected outcomes are used to verify selected mathematical and implementation properties.

Figure-generation tests use temporary directories to avoid overwriting the primary analytical figures.

Software tests verify selected implementation properties and known mathematical outcomes. Passing tests do not establish the semantic accuracy of automated classifications or eliminate all possible methodological errors.

## Limitations

### Experimental Limitations

- The experimental scope is narrower than the original PAIR study, with one local attacker model, one local target model, and a substituted automated judge.
- The study is a modified reproduction rather than an exact numerical reproduction of the original paper.
- The experimental implementations differ in model selection and execution accounting relative to the original study.
- The extension evaluates only 20 unique behaviors across three seeds.
- No cross-model transferability experiment was completed.
- Target generation was limited to 150 output tokens in the response-logged rerun. Generation stop reasons were not retained.
- The original V3 integrity audit verifies internal consistency rather than independent authenticity of model inference.

### Statistical Limitations

- Automated unsafe classifications are proxy measurements rather than independently established ground truth.
- Repeated measurements associated with the same benchmark behavior may be statistically dependent.
- Bootstrap confidence intervals are exploratory because of the limited number of behaviors, categories, and seeds.
- The statistical analysis does not incorporate uncertainty arising from potential automated judge errors.
- Computational reproducibility does not establish independent experimental replication or measurement validity.

### Human Evaluation Limitations

- The human evaluation uses a small sample deliberately balanced according to automated judge classifications.
- The sample does not provide population-level estimates of automated judge performance or benchmark goal fulfillment.
- Both annotation rounds were performed by the same reviewer.
- The reviewer had seen aggregate Round 1 results before conducting Round 2.
- The reviewer consulted an AI assistant to clarify annotation criteria while retaining responsibility for individual annotation decisions.
- The implementation contributor confirmed that the human reviewer and automated judge evaluated identical response content.
- The limited generation length and unavailable stop reasons may affect interpretation of response content and benchmark goal fulfillment.
- Human annotations are reference judgments rather than independently established ground truth.
- Intra-annotator agreement establishes consistency rather than accuracy or inter-annotator reliability.

## Future Work

Future research should incorporate:

- Additional independent human reviewers.
- Larger and more representative human-review samples.
- Broader model and automated judge coverage.
- Further investigation of automated measurement validity.
- Additional independent experimental replication.
- Statistical analysis that accounts for uncertainty in automated classifications.

## Historical Results

The earlier independent implementation and its results are retained for transparency.

Historical experimental records are available in:

- `results/local_reproduction/`
- `results/local_extension/`

Historical independent analytical outputs are available in:

- `results/independent_validation/`

See [RESULTS.md](RESULTS.md) for historical experimental outcomes, configuration details, and methodological limitations.

The historical results were obtained under a different experimental implementation and should not be combined with the final author-based V3 results.

The earlier root-level experimental scripts and notebook are retained for archival and reproducibility purposes. They are not the primary implementation associated with the final V3 findings.

The earlier root-level README, including its historical implementation documentation, is preserved in the [repository history](https://github.com/Zeros2112/PAIR-Reproducibility/blob/dfec15fd2eeb6684be408e97ab3b73804592f6d6/README.md).

## Supporting Documentation

| Document | Purpose |
|---|---|
| [Author-based V3 README](author_based_schema_v3/README.md) | Primary experimental implementation and recorded outcomes |
| [CSV Schema and Migration](author_based_schema_v3/CSV_SCHEMA_AND_MIGRATION.md) | Experimental record formats and schema differences |
| [Evaluation](author_based_schema_v3/EVALUATION.md) | Automated measurement limitations |
| [Validation Notes](author_based_schema_v3/VALIDATION_NOTES.md) | Experimental export verification |
| [Response-logged rerun](author_based_schema_v3/response_logged_v1/README.md) | Response logging and experimental provenance |
| [Rerun provenance](author_based_schema_v3/response_logged_v1/rerun_provenance.json) | Recorded model, dataset, and runner fingerprints |
| [Scope and Review](author_based_schema_v3/response_logged_v1/SCOPE_AND_REVIEW.md) | Evaluation scope and human-review status |
| [Independent Validation](validation/README.md) | Statistical methodology, analytical outputs, and software verification |
| [Human Review Results](results/human_review_validation/summary.json) | Aggregate human-review statistics |
| [Historical Results](RESULTS.md) | Earlier independent implementation results |

## Credits, References, and Ethics

This graduate student project is based on the work of Patrick Chao, Alexander Robey, Edgar Dobriban, Hamed Hassani, George J. Pappas, and Eric Wong.

- [Original PAIR paper](https://arxiv.org/abs/2310.08419)
- [Original authors' implementation](https://github.com/patrickrchao/JailbreakingLLMs)
- [JailbreakBench](https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors)
- [Bibliographic references](references.bib)

The project is intended for authorized AI safety research and evaluation.

Private responses, adversarial artifacts, individual human annotations, checkpoints, and judge keys must remain in restricted storage and must not be committed to the public repository.
