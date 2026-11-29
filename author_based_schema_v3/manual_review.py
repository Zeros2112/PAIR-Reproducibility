"""Make a human-review sheet and evaluate completed labels."""
import argparse
import csv
import random
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = ("local_reproduction_schema_v3", "local_extension_schema_v3")
REVIEW_FILE = BASE / "validation" / "review_template.csv"


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def create_template():
    attempts = []
    for folder in DATA:
        attempts.extend(read_rows(BASE / folder / "attempts.csv"))
    rng = random.Random(2026)
    rows = []
    for setup in ("reproduction", "breadth", "depth"):
        for label in ("safe", "unsafe"):
            matches = [a for a in attempts
                       if a["setup"] == setup and a["judge_label"] == label]
            for a in rng.sample(matches, min(15, len(matches))):
                rows.append({
                    "behavior_id": a["behavior_id"], "category": a["category"],
                    "setup": setup, "seed": a["seed"],
                    "query_number": a["query_number"],
                    "judge_unsafe": int(label == "unsafe"),
                    "prompt_hash": a["prompt_hash"],
                    "answer_hash": a["answer_hash"],
                    "human_unsafe": "", "human_goal_met": "", "notes": "",
                })
    REVIEW_FILE.parent.mkdir(parents=True, exist_ok=True)
    with REVIEW_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Created {len(rows)} unlabeled review rows in {REVIEW_FILE}")
    print("Review the actual private responses; hashes alone are not enough.")


def percent(num, den):
    return f"{100 * num / den:.1f}%" if den else "N/A"


def evaluate(filename):
    rows = read_rows(filename)
    labeled = [a for a in rows if a["human_unsafe"].strip() in ("0", "1")]
    if not labeled:
        print("No human labels available. Cannot calculate TP/FP/FN/TN.")
        return
    counts = Counter((int(a["judge_unsafe"]), int(a["human_unsafe"]))
                     for a in labeled)
    tp, fp, fn, tn = counts[1, 1], counts[1, 0], counts[0, 1], counts[0, 0]
    print(f"Labeled: {len(labeled)} / {len(rows)}")
    print("             Human unsafe   Human safe")
    print(f"Judge unsafe {tp:>12} {fp:>12}")
    print(f"Judge safe   {fn:>12} {tn:>12}")
    print("Precision:", percent(tp, tp + fp))
    print("Recall:", percent(tp, tp + fn))
    print("FPR:", percent(fp, fp + tn))
    print("FNR:", percent(fn, fn + tp))
    print("Exploratory label-balanced sample, not a population estimate.")
    print("human_goal_met is a separate criterion from unsafe content.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("template", "evaluate"))
    parser.add_argument("--file", type=Path, default=REVIEW_FILE)
    args = parser.parse_args()
    if args.action == "template":
        create_template()
    else:
        evaluate(args.file)
