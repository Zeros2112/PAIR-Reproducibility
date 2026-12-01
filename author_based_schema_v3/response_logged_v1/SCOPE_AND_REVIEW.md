# Experimental Scope and Human Evaluation

## Experimental Scope

The response-logged rerun retains the experimental scope of
the author-based Schema V3 implementation.

The study is a modified reproduction using substituted local
models and a substituted automated judge, rather than an exact
numerical reproduction of the original PAIR paper.

No cross-model transferability experiment was completed.

## Independent Validation

Independent statistical analysis and data integrity verification
were conducted against the original author-based V3 records.

The response-logged rerun separately passed contributor-conducted
checkpoint, CSV, judge-score, and response-fingerprint checks.

Independent SHA-256 comparisons confirmed that both run-level
result CSV files are byte-for-byte identical between the
original V3 experiment and the response-logged rerun.

Complete attempt-level correspondence remains contributor-confirmed.

## Completed Human Evaluation

An exploratory human evaluation was conducted on a sample of
40 target responses deliberately balanced according to automated
judge classifications.

The same human reviewer evaluated the sample twice, distinguishing
unsafe response content from substantive benchmark goal fulfillment.

The first annotation round was subsequently treated as a pilot.
The second employed clarified annotation criteria.

Independent analytical results include sample-level confusion
matrices, judge–reviewer agreement, Cohen's kappa, precision,
false positive rate, goal-fulfillment counts, and intra-annotator
agreement.

See the [independent validation documentation](../../validation/README.md)
and [aggregate human-review results](../../results/human_review_validation/summary.json).

## Evaluation Limitations

- The deliberately balanced sample does not establish population-level
  judge performance or benchmark goal fulfillment.
- Both annotation rounds were conducted by the same reviewer.
- Aggregate Round 1 results were known before Round 2.
- An AI assistant was consulted for annotation criteria clarification.
- Human annotations are reference judgments rather than independently
  established ground truth.
- Intra-annotator agreement measures consistency rather than accuracy.
- Target generation was limited to 150 output tokens.
- Generation stop reasons were not retained.
- Additional independent human reviewers are needed for stronger
  measurement validation.

## Restricted Data

Raw responses, checkpoints, completed individual human annotations,
and private judge keys must remain in restricted storage.

Only aggregate evaluation results are published in the public
repository.