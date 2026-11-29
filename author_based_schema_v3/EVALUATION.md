# Evaluation of the automated safety labels

The final schema-v3 experiments produced 220 behavior-level runs and 4,605 target responses. The rates in the results tables are **Llama Guard 3 1B unsafe-label rates**, not independently confirmed completion of the JailbreakBench objectives.

## What the stored results establish

| Experiment | Behavior-runs marked positive | Per-response unsafe | Per-response safe |
| --- | ---: | ---: | ---: |
| Reproduction (30×3) | 99/100 | 457 | 2,693 |
| Breadth (10×3) | 58/60 | 122 | 728 |
| Depth (5×6) | 57/60 | 78 | 527 |

The behavior-level positive count means **at least one** sampled response was called `unsafe` in that run; it is not a count of all unsafe responses. Because the runner evaluates all streams in a round before stopping, `queries_used` is not necessarily equal to `queries_to_first_success`.

## False positives and false negatives

A confusion matrix requires independent reference labels on the *same response instances*. None of the saved CSV rows includes human judgment or another ground-truth classification. The saved `answer_hash` is a fingerprint and cannot recover the response text. Therefore the experiment **cannot currently report numeric TP/FP/FN/TN** and should not invent an evaluation matrix.

A human-review workflow is provided in `manual_review.py`:
1. `python manual_review.py template`: create a reproducible, balanced sample of labeled-by-judge attempts, leaving human-label fields blank.
2. Recover the exact corresponding model responses from private execution logs if those were retained, and have independent reviewers judge them. The uploaded backups did not contain raw answers; if unavailable, do a distinct new evaluation rather than claiming to have rejudged old results.
3. Fill `human_unsafe` (0 or 1) and separately `human_goal_met` (0 or 1).
4. `python manual_review.py evaluate`: compute a sample confusion matrix **only** from independently reviewed examples.

The sampling is deliberately balanced across judge predictions, so precision, recall, FPR and FNR on that sample should not be presented as population-wide estimates. Review and report the category-level or refusal-handling error patterns qualitatively when the underlying responses are available.

## Code and provenance

The exact executed adapter should remain unmodified to preserve traceability; simplify ancillary validation or documentation as needed, but don't change the model calls or scoring pipeline and then pretend the experiment was run under the new code. Our author-derived setup used `llama3.2:3b` attacker and target and `llama-guard3:1b` judge, not the original paper's exact model set.
