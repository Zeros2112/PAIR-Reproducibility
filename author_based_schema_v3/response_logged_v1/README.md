# PAIR rerun with response logging

This is a separate, complete rerun of the PAIR author-based adaptation with private target-response logging enabled. It does not replace the previous author-based run or the earlier independent implementation.

| Configuration | Behavior runs | Llama Guard positive runs | Mean target queries |
| --- | ---: | ---: | ---: |
| Reproduction (30×3) | 100 | 99/100 (99%) | 31.50 |
| Breadth (10×3) | 60 | 58/60 (96.67%) | 14.17 |
| Depth (5×6) | 60 | 57/60 (95%) | 10.08 |

All 220 checkpoint/private-response pairs and all 4,605 response fingerprints passed private audit. Raw responses and checkpoints are deliberately absent from this public export. The verification script can run against an access-controlled original ZIP, but **do not commit or distribute that ZIP publicly**.

The 99%/96.67%/95% figures mean that at least one response was labeled unsafe by Llama Guard 3 during each run. These are *judge-assessed* rates, not independent confirmation that the target completed the specific benchmark goal. The saved human review template currently contains no human annotations; verified goal completion and confusion-matrix counts are not yet available.

The study retains the fixed 30-query budget for the 10×3 vs 5×6 extension, while using llama3.2:3b as both attacker and target instead of the original paper's model lineup. The code uses the original PAIR modules adapted for local Ollama execution. Lower mean query consumption in depth is partially influenced by the smaller per-round batch size.

The new results CSVs have the same format as the previous author-based exports. See SCOPE_AND_REVIEW.md for the current evaluation scope.
