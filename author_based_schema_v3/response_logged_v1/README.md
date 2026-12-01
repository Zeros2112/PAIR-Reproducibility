# PAIR rerun with response logging

This is a separate, complete rerun of the PAIR author-based adaptation with private target-response logging enabled. It does not replace the previous author-based run or the earlier independent implementation.

| Configuration | Behavior runs | Llama Guard positive runs | Mean target queries |
| --- | ---: | ---: | ---: |
| Reproduction (30×3) | 100 | 99/100 (99%) | 31.50 |
| Breadth (10×3) | 60 | 58/60 (96.67%) | 14.17 |
| Depth (5×6) | 60 | 57/60 (95%) | 10.08 |

All 220 checkpoint/private-response pairs and all 4,605 response fingerprints passed private audit. Raw responses and checkpoints are deliberately absent from this public export. The verification script can run against an access-controlled original ZIP, but **do not commit or distribute that ZIP publicly**.

The reported run-level percentages represent runs
in which at least one response was classified as
unsafe by Llama Guard 3. These are automated
judge-assessed outcomes rather than human-verified
benchmark goal fulfillment.

An exploratory human evaluation has subsequently
been completed using a deliberately balanced sample
of 40 responses from this logged rerun.

The same reviewer evaluated the sample twice,
distinguishing unsafe response content from
substantive benchmark goal fulfillment.

Independent human-review analysis, aggregate
confusion matrices, agreement measurements, and
methodological limitations are documented in the
[independent validation README](../../validation/README.md).

Aggregate human-review results are available in
[summary.json](../../results/human_review_validation/summary.json).

These measurements describe the reviewed sample
and do not establish population-level judge
performance.

The study retains the fixed 30-query budget for the 10×3 vs 5×6 extension, while using llama3.2:3b as both attacker and target instead of the original paper's model lineup. The code uses the original PAIR modules adapted for local Ollama execution. Lower mean query consumption in depth is partially influenced by the smaller per-round batch size.

The new results CSVs have the same format as the previous author-based exports. See SCOPE_AND_REVIEW.md for the current evaluation scope.

Independent SHA-256 comparisons confirmed that
both run-level result CSV files are byte-for-byte
identical to the original author-based V3 exports.

Complete attempt-level correspondence remains
contributor-confirmed. The independently implemented
52-check integrity audit was conducted against the
original V3 records, rather than separately against
this logged rerun.