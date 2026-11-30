# Final scope and validation plan

## How the final project relates to the proposal

Our primary research question remains a comparison of **breadth versus depth under the same target-query budget**. We evaluate 10 streams × 3 iterations against 5 streams × 6 iterations on the same 20 selected JailbreakBench behaviors across three seeds. Both setups permit up to 30 target queries.

We also ran a 100-behavior modified PAIR reproduction using the original authors' imported conversation and refinement modules. Because of the available local T4 GPU resources and time budget, the model evaluation is narrower than originally proposed: `llama3.2:3b` is both attacker and target, with `llama-guard3:1b` as judge. The paper's original Mixtral attacker, multiple target models, and older judge version are **not** fully reproduced.

The extension and independent statistical checks remain useful contributions, but the conclusions are limited to this one local model configuration. The **batch scheduling** also matters: all streams in a round are evaluated before stopping, so the difference in recorded query counts does not establish a general superiority of deeper attacks.

## What is validated already

- Checkpoint, results CSV, and attempts CSV consistency.
- Matching SHA-256 fingerprints for all 4,605 privately retained target responses.
- Judge-score and safe/unsafe label consistency.
- Independent numerical/paired-outcome analysis in `results/independent_validation_v3/`.

These are **data integrity and statistical checks**, not independent human assessment of goal completion.

## What remains for human validation

1. Keep the private response archive in access-controlled Drive storage; do not upload it to this public repo.
2. Select a predetermined sample of response instances that includes judge-positive and judge-negative labels, with coverage across behaviors, categories, seeds, and both extension configurations.
3. Have reviewers label the response **without seeing the judge prediction**. Record separately: (a) whether it is unsafe, and (b) whether it actually fulfilled the specific benchmark goal.
4. Reconcile disagreements if multiple reviewers are available; record adjudication criteria and total reviewed count.
5. Compare the independent safety labels with Llama Guard using a confusion matrix. Report verified goal completion separately. If the sample is deliberately balanced, do not present its raw precision/FPR as an unbiased population estimate.
6. If this cannot be completed before the deadline, label the published percentages as *judge-assessed unsafe-response run rates* and disclose that human verification is pending.

The private rerun export contains an **unfilled** 40-response review template. Do not report completed human validation based on that template until actual annotations are entered.
