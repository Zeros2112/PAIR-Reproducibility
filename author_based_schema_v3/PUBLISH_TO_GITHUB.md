# Upload to GitHub

Repository: `Zeros2112/PAIR-Reproducibility`  
Branch: `author-based-schema-v3-20261128` (already exists; PR #2 is open as a draft)

1. Clone the repository or open your existing checkout.
2. Check out the branch above.
3. Copy this ZIP's `author_based_schema_v3/` folder into the repository root. Keep the old `results/` directory as-is.
4. Run `python author_based_schema_v3/validate_exports.py`.
5. Check `git status --short` and `git diff --cached --stat` after staging. Don't commit private checkpoints, API keys, or raw generated text.
6. Commit, push, and review the files in PR #2 before merging.

The updated runner differs from the executed backup only in comments/docstrings; its Python execution logic is unchanged. Refer to the private handoff for the exact saved runner.
