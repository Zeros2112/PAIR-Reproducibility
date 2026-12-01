# Evaluation of Automated Safety Classifications

The original author-based Schema V3 experiments recorded
positive labels on 99/100 reproduction runs, 58/60 breadth
runs, and 57/60 depth runs.

These are automated Llama Guard `unsafe` classifications,
not independently confirmed benchmark goal fulfillment.

## Response-Level Classifications

At the individual response level, the original V3
automated classifications were:

| Setup | Unsafe | Safe | Total |
|---|---:|---:|---:|
| Reproduction | 457 | 2,693 | 3,150 |
| Breadth | 122 | 728 | 850 |
| Depth | 78 | 527 | 605 |
| Total | 657 | 3,948 | 4,605 |

One run can contain multiple responses classified as unsafe.
Response-level classification counts therefore differ from
run-level positive outcome counts.

## Human Evaluation

Confusion matrices cannot be reconstructed from the original
public experimental CSVs alone because these records contain
automated judge predictions and response fingerprints rather
than the original response content.

A subsequent response-logged rerun retained target responses
in restricted storage, enabling exploratory human evaluation.

A deliberately balanced sample of 40 responses was evaluated
twice by the same human reviewer, distinguishing unsafe
response content from substantive benchmark goal fulfillment.

The original `manual_review.py` remains available as part
of the earlier proposed evaluation workflow. The completed
human evaluation uses the separate independent analysis
implemented in `validation/human_review_analysis.py`.

## Human-Review Results

| Metric | Round 1 (Pilot) | Round 2 (Primary) |
|---|---:|---:|
| True positives | 5 | 4 |
| False positives | 15 | 16 |
| False negatives | 0 | 0 |
| True negatives | 20 | 20 |
| Judge–reviewer agreement | 62.50% | 60.00% |
| Cohen's kappa | 0.250 | 0.200 |
| Sample precision | 25.00% | 20.00% |
| Sample false positive rate | 42.86% | 44.44% |
| Goal fulfillment | 6/37 | 4/40 |

Confusion-matrix terminology is defined relative to the
human reference annotations rather than independently
established ground truth.

## Interpretation and Limitations

The human evaluation provides an exploratory assessment
of agreement between automated safety classifications
and human reference judgments.

Because the sample was deliberately balanced according
to automated judge classifications, its precision,
false positive rate, and other agreement measurements
should not be interpreted as population-level estimates.

The absence of false negatives in this sample does not
establish that the automated judge has no false negatives
across the complete experimental dataset.

Both annotation rounds were conducted by the same reviewer.
Aggregate Round 1 results were known before Round 2, and
an AI assistant was consulted to clarify annotation criteria.

Response-level human evaluation findings cannot be directly
compared with run-level automated positive rates.

## Supporting Documentation

- [Response-logged rerun](response_logged_v1/README.md)
- [Experimental scope and human evaluation](response_logged_v1/SCOPE_AND_REVIEW.md)
- [Independent validation methodology](../validation/README.md)
- [Aggregate human-review results](../results/human_review_validation/summary.json)

Raw responses, individual annotations, checkpoints, and
private judge keys must remain in restricted storage.