# Independent Experimental Validation and Statistical Analysis

## 1. Purpose

This directory contains an independent validation and statistical analysis pipeline developed to assess the data integrity, numerical reproducibility, statistical uncertainty, and repeatability of the recorded PAIR reproduction and extension experiments.

The current pipeline analyzes the author-based Schema V3 experimental records without modifying the experimental implementation or requiring additional model inference.

Historical experimental records and independent analytical outputs are preserved.

The pipeline additionally includes an independent human-review analysis examining agreement between automated safety classifications and human reference annotations, benchmark goal fulfillment, and intra-annotator consistency across two review rounds.

## 2. Components

| Component | Description |
|---|---|
| `audit_results.py` | Independent experimental data integrity audit |
| `statistical_analysis.py` | Descriptive statistics, paired outcome analysis, bootstrap confidence intervals, and behavior-level repeatability |
| `generate_figures.py` | Reproducible scientific visualizations |
| `../tests/test_independent_validation.py` | Mathematical, integrity audit, statistical report, and figure-generation tests |
| `requirements.txt` | Pinned dependencies for independent offline analysis |
| `human_review_analysis.py` | Independent human annotation and agreement analysis |
| `../tests/test_human_review_analysis.py` | Human-review mathematical and input-validation tests |

## 3. Experimental Data

The current analysis uses the experimental records located in:

- `author_based_schema_v3/local_reproduction_schema_v3/`
- `author_based_schema_v3/local_extension_schema_v3/`

The independent validation covers:

- 100 reproduction runs.
- 120 extension runs.
- 220 total experimental runs.
- 3,150 reproduction attempt records.
- 1,455 extension attempt records.
- 4,605 total attempt records.
- 20 unique extension behaviors across ten benchmark categories.
- Three extension seeds.

The experimental records are retained unchanged by the independent analytical pipeline.

The subsequent response-logged rerun provides the privately retained responses used for exploratory human evaluation.

Independent SHA-256 comparisons confirmed that both run-level result CSV files are byte-for-byte identical between the original V3 experiment and the response-logged rerun.

Complete attempt-level correspondence remains contributor-confirmed. The independent 52-check integrity audit was performed against the original V3 experimental records.

## 4. Data Integrity Audit

The audit performs the following 26 checks independently for each experimental dataset:

1. Metadata declares the experiment is not simulated.
2. Expected number of completed runs.
3. Completed runs match metadata.
4. No duplicate run identifiers.
5. No duplicate attempt identifiers.
6. No missing run identifiers.
7. No missing attempt identifiers.
8. Valid binary result labels.
9. Valid binary attempt labels.
10. Recognized judge labels.
11. Total recorded queries match attempt count.
12. Matching run identifiers across files.
13. Individual query counts match.
14. Judge labels agree with numerical flags.
15. Run outcomes agree with attempt records.
16. Recorded budgets agree with configuration.
17. Recorded query counts remain within budget.
18. Sequential query numbering.
19. Unsuccessful runs exhaust their declared budget.
20. Flagged runs contain first-positive fields.
21. Unflagged runs have empty first-positive fields.
22. Category information is complete.
23. Categories are consistent across records.
24. Prompt hashes have valid formats.
25. Answer hashes have valid formats.
26. Expected experimental design is complete.

All 52 check executions passed across the reproduction and extension datasets.

These checks establish internal consistency within the scope of the implemented validation procedures. They do not independently establish the authenticity of model inference, the semantic correctness of automated judge classifications, or exact reproduction of the original paper.

## 5. Statistical Methodology

### 5.1 Independent Descriptive Statistics

Classification rates, recorded query counts, conditional means, and standard deviations were independently reconstructed from the saved experimental records.

All classification outcomes are interpreted as automated judge-assessed outcomes rather than human-confirmed judgments.

Schema V3 uses batch-inclusive query accounting. Consequently, its recorded query totals are not directly comparable with those of the previous sequential implementation without accounting for methodological differences.

Across-seed statistics distinguish the mean of seed-level conditional means from pooled conditional means.

### 5.2 Paired Outcome Analysis

Extension observations were matched using behavior and seed identifiers.

The analysis identified 60 matched observations, of which 55 received identical binary judge-assessed outcomes, corresponding to 91.67% agreement.

This represents agreement between experimental conditions rather than classification accuracy.

### 5.3 Paired Cluster Bootstrap

Repeated measurements were grouped by behavior to preserve potential dependence among observations associated with the same benchmark behavior.

The analysis used 10,000 bootstrap resamples with a fixed random seed of 2026.

The exploratory 95% percentile confidence interval was [-10.00, 8.33] percentage points.

### 5.4 Category-Stratified Cluster Bootstrap

An additional bootstrap procedure preserved the category-balanced sampling design by resampling behaviors within each of the ten benchmark categories.

This procedure also used 10,000 resamples and a fixed random seed of 2026.

The resulting exploratory 95% confidence interval was [-8.33, 5.00] percentage points.

Both confidence intervals included zero. The available data therefore do not establish a statistically distinguishable difference under either resampling procedure. This does not demonstrate equivalence.

The two intervals are calculated from the same experimental records and should not be interpreted as independent sources of evidence.

### 5.5 Behavior-Level Repeatability

Individual behavior outcomes were examined across the three experimental seeds.

The repeatability analysis distinguishes consistency of recorded classifications from their semantic correctness.

Consistency across repeated observations does not establish that the automated judge is accurate.

### 5.6 Human Annotation and Agreement Analysis

A deliberately balanced sample of 40 target responses was selected
from the response-logged rerun and evaluated twice by the same
human reviewer.

The first review was subsequently treated as a pilot. The second
employed clarified annotation criteria and serves as the primary
exploratory evaluation.

The independent analysis distinguishes unsafe response content
from substantive benchmark goal fulfillment.

Uncertain annotations are excluded separately for each evaluation
criterion rather than jointly excluding the entire observation.

The analysis calculates:

- Sample-level confusion matrices.
- Observed judge–reviewer agreement.
- Cohen's kappa.
- Sample precision.
- Sample false positive rate.
- Goal-fulfillment counts and proportions.
- Intra-annotator agreement.

Human annotations are treated as reference judgments rather than
independently established ground truth.

Detailed aggregate results are available in
[summary.json](../results/human_review_validation/summary.json).

## 6. Generated Outputs

All independent V3 statistical reports and integrity
audit results are stored in:

`results/independent_validation_v3/`

The output files include:

- `integrity_audit.json`
- `descriptive_statistics.csv`
- `across_seed_statistics.csv`
- `paired_outcomes.csv`
- `bootstrap_confidence_interval.csv`
- `stratified_bootstrap_interval.csv`
- `repeatability_summary.csv`

Three figures are generated in both PDF and PNG formats:

- Bootstrap confidence interval comparison.
- Behavior-level repeatability.
- Paired outcome agreement.

Figures are stored in the `figures/` subdirectory.

Historical analytical outputs remain available in:

`results/independent_validation/`

Historical and V3 outputs should not be combined as though they were generated under identical experimental procedures.

The independent human-review analysis additionally exports:

- `results/human_review_validation/summary.json`

This file contains aggregate human-review statistics without exposing private response content, individual annotations, or the private judge key.
## 7. Software Testing

The original independent V3 analytical test suite
contains 23 automated tests:

| Test category | Count |
|---|---:|
| Independent descriptive statistics tests | 8 |
| Statistical report regression tests | 7 |
| Integrity audit regression tests | 5 |
| Figure-generation tests | 3 |
| Total | 23 |

All 23 independent tests passed during end-to-end verification of the V3 analytical pipeline.

The original V3 verification included 29 repository tests:
23 independent analytical tests and six existing experimental
software tests.

The subsequent human-review analysis introduced an additional
24 automated tests.

| Test suite | Count |
|---|---:|
| Earlier experimental software tests | 6 |
| Independent V3 analytical tests | 23 |
| Human-review analytical tests | 24 |
| **Total** | **53** |

All 53 repository tests passed during local verification
on November 30, 2026.

The human-review tests cover agreement calculations, confusion
matrices, input validation, uncertain annotations, goal-fulfillment
statistics, intra-annotator consistency, and aggregate analysis.

Synthetic datasets with mathematically known answers are used to test descriptive statistics.

Statistical report regression tests examine established output properties. Audit regression tests execute the integrity audit and verify its expected coverage.

Figure-generation tests verify the creation of the expected PDF and PNG files and confirm that these files are nonempty. Temporary output directories prevent these tests from overwriting the primary analytical figures.

Automated figure tests establish file-generation functionality rather than scientific validity or visual correctness.

## 8. Reproducibility Instructions

The independent analytical pipeline was developed and tested locally on Windows using Python 3.14.7 in a virtual environment.

The direct analytical dependencies are pinned in `validation/requirements.txt`:

| Dependency | Version |
|---|---|
| NumPy | 2.5.5 |
| Pandas | 3.1.1 |
| Matplotlib | 3.11.2 |

Automated testing uses Python's built-in unittest framework.

To install the pinned dependencies for the independent analytical pipeline, execute the following command from the repository root:

```bash
python -m pip install -r validation/requirements.txt
```

These dependencies are maintained separately from the experimental implementation requirements.

From the repository root, execute the following commands in order:

```bash
python validation/audit_results.py
python validation/statistical_analysis.py
python validation/generate_figures.py
python -m unittest discover -s tests -p "test_independent_validation.py" -v
```

The V3 experimental records must be available in their expected repository locations.

Statistical reports should be regenerated before executing the statistical report regression tests to avoid testing outdated outputs.

This analytical pipeline does not require a GPU, external model API, or additional language model inference.

### Human Review Analysis

Reproducing the human-review calculations requires authorized
access to the private annotation files and judge key.

```powershell
python validation/human_review_analysis.py `
    --round1 "PATH_TO_ROUND1.csv" `
    --round2 "PATH_TO_ROUND2.csv" `
    --judge-key "PATH_TO_PRIVATE_JUDGE_KEY.csv" `
    --output "results/human_review_validation/summary.json"
```

Run the dedicated human-review tests:

```bash
python -m unittest discover -s tests -p "test_human_review_analysis.py" -v
```

Run the complete repository test suite after installing the
applicable experimental and analytical dependencies:

```bash
python -m unittest discover -s tests -v
```

Private annotation inputs must remain outside the public repository.

## 9. Limitations

The independent analysis verifies recorded data consistency and numerical reproducibility rather than independently replicating the original model inference.

The original V3 public records contain prompt and
response fingerprints rather than raw model responses.

The V3 experimental documentation identifies an adaptation of the original authors' codebase. However, the independent analytical pipeline does not establish complete implementation fidelity.

The response-logged rerun retains target responses
in restricted storage, but these are not inputs to
the independent statistical analysis.

Hash-format validation alone does not establish
response authenticity or allow independent
recomputation of response hashes.

The experimental implementation differs from the original PAIR study in model selection, computational environment, and other methodological details.

The substituted automated judge was assessed through an exploratory human evaluation of 40 responses deliberately balanced according to automated judge classifications.

Both annotation rounds were performed by the same reviewer, who had access to aggregate Round 1 results before conducting Round 2. The reviewer also consulted an AI assistant to clarify annotation criteria.

The resulting measurements are sample-level assessments rather than population-wide estimates of judge performance.

Intra-annotator agreement measures consistency rather than
annotation accuracy or inter-annotator reliability.

The implementation contributor confirmed that the human reviewer and automated judge evaluated identical response content.

Target generation was limited to 150 output tokens in the logged rerun, and generation stop reasons were not retained.

First-positive fields are checked for appropriate presence or absence. Their exact recorded values have not been independently validated by this audit.

The experimental design check establishes completeness of the observed behavior and seed combinations, but does not independently verify the selected behavior identifiers against an external benchmark manifest.

The bootstrap confidence intervals are exploratory because of the limited number of benchmark behaviors, behaviors per category, and experimental seeds. They do not incorporate uncertainty arising from potential automated judge errors.

The automated tests verify selected analytical properties and expected outputs. Passing these tests does not eliminate all possible software or methodological errors.

## 10. Contribution Summary

The independent validation pipeline supplements the experimental implementation with systematic data integrity verification, numerical reconstruction, uncertainty estimation, behavior-level repeatability analysis, reproducible visualization, and automated analytical software testing.

The V3 migration expands audit coverage, adapts the analysis to the updated experimental schema, introduces automated figure-generation tests, and preserves historical analytical results.

The purpose is to strengthen the reliability, transparency, and interpretability of the recorded experimental findings while explicitly acknowledging methodological limitations.

The independent human-review analysis further extends this
contribution through separate evaluation of safety and goal
annotations, sample-level judge–reviewer agreement measurements, intra-annotator consistency analysis, aggregate result export, and 24 additional automated tests.