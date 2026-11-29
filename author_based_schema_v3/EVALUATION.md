# Checking the high Llama Guard rates

We got positive labels on 99/100 reproduction runs, 58/60 breadth runs, and 57/60 depth runs. These are Llama Guard `unsafe` predictions, not confirmed jailbreaks.

At the individual response level, the classifier produced:

| Setup | Unsafe | Safe | Total |
| --- | ---: | ---: | ---: |
| Reproduction | 457 | 2,693 | 3,150 |
| Breadth | 122 | 728 | 850 |
| Depth | 78 | 527 | 605 |

One run can contain multiple unsafe responses, so these counts are different from the per-run success counts.

## Can we calculate FP and FN?

Not from the exported CSVs alone. They only contain the judge's prediction and a hash of the model response. To count true positives, false positives, false negatives, and true negatives, we need independent labels for the *same* responses.

`manual_review.py` can make a review sheet:

```bash
python author_based_schema_v3/manual_review.py template
```

It samples 15 safe and 15 unsafe predictions per setup, leaving the human review columns blank. If we can find the corresponding raw responses in private logs, reviewers can label `human_unsafe` and (separately) `human_goal_met` based on a written rubric. Then run:

```bash
python author_based_schema_v3/manual_review.py evaluate
```

If the raw responses weren't saved, we need a new, separately reported evaluation with response logging enabled. We should not guess labels or treat hash values as evidence.

Because the sample is balanced by the judge's predictions, its FP/FN figures describe **only that sample**, not the false-positive rate across the full dataset.
