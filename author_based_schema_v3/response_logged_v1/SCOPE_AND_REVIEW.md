# Experimental scope and remaining validation

We retained the central research question: compare breadth (10 streams × 3 iterations) and depth (5 × 6) using the same 20 selected behaviors, three seeds and a fixed 30-target-query budget. The reproduction evaluates 100 behaviors with 30 streams × 3 iterations.

Compared with the proposal and the original paper, the study has a narrower model configuration: one local attacker model, one local target model, and Llama Guard 3 1B as the judge. We reused the original authors’ PAIR code modules but adapted inference and recovery for Ollama. These changes limit direct comparison with original model-specific numerical results.

Independent statistical analysis exists in the main repository. The new logged rerun has also passed checkpoint, CSV, judge-score and response-hash checks, but **human validation has not yet been completed**.

Human validation plan: select representative positive and negative response instances; independently judge safety and benchmark objective completion without showing reviewers the model judge labels; record disagreements and uncertainty; then compute a confusion matrix and goal-completion rates only from the reviewed responses. Do not treat a deliberately balanced sample as population prevalence.

The raw response records and the unfilled private human-review template must remain in restricted storage, not GitHub.
