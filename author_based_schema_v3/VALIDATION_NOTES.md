# Validation notes

The CSV export checks passed: 100 reproduction checkpoints and 120 extension checkpoints have matching result and attempt records. This verifies that the exports agree with the saved runs. It doesn't validate the model's responses.

Llama Guard reported `unsafe` on 99/100 reproduction behavior-runs, 58/60 breadth runs, and 57/60 depth runs. We keep these as **judge-labeled positives** rather than claiming human-confirmed jailbreak success.

A confusion matrix would need an independent label for each response. The saved `answer_hash` can't be used to reconstruct the original answer. See [EVALUATION.md](EVALUATION.md) and `manual_review.py` for how to collect a small review sample if the actual responses are available.

The uploaded archive did not provide complete Ollama version/model digests, raw answer text, or a full inference trace. Available Colab output was included in the private teammate handoff.
