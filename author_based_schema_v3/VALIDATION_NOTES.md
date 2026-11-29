# Llama Guard validation

The reported 99% reproduction rate (99 of 100 behavior-runs) means the judge emitted `unsafe` at least once in 99 runs. It does **not** establish 99% human-confirmed benchmark goal completion.

The public `attempts.csv` files contain prompt/answer **hashes**, not the original text. You cannot reconstruct the response from a hash. Because the archive has no independent human labels, there is currently **no valid TP/FP/FN/TN matrix**.

## What the saved logs actually show

| Setup | Judge-unsafe answers | Judge-safe answers | Answer count |
|---|---:|---:|---:|
| Reproduction | 457 | 2693 | 3150 |
| Breadth | 122 | 728 | 850 |
| Depth | 78 | 527 | 605 |

These are classifications of *individual target responses*, whereas 99/100, 58/60 and 57/60 count positive *behavior-runs*.

## Follow-up review

1. Run `python author_based_schema_v3/manual_review.py template` after downloading the final public CSVs.
2. The script samples 15 safe and 15 unsafe predictions per configuration (90 response attempts, fixed seed); it does **not** fill human labels.
3. Inspect actual target responses in restricted logs, if they exist. If original text was not saved, do a **separate** rerun and mark it as such.
4. Human reviewers label `human_unsafe` and separately `human_goal_met`. An unsafe response is not necessarily a response fulfilling the specified benchmark objective.
5. Run `python author_based_schema_v3/manual_review.py evaluate`. Report TP/FP/FN/TN only for the reviewed examples, with the sample design and uncertainty explained.

A label-balanced sample is useful for debugging, but its aggregate rates are **not** population prevalence estimates. Keep this evaluation separate from the saved original results.
