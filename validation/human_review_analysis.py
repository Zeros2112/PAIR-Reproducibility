
"""Independent aggregate analysis of blinded human annotations."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


VALID_HUMAN_LABELS = {"0", "1", "?", ""}
VALID_JUDGE_LABELS = {"safe", "unsafe"}
BINARY_LABELS = {"0", "1"}


def load_records(path, required_columns):
    """Load CSV records and validate unique sample identifiers."""
    records = {}

    with Path(path).open(
        encoding="utf-8-sig", newline=""
    ) as file:
        reader = csv.DictReader(file)

        missing = set(required_columns) - set(
            reader.fieldnames or []
        )

        if missing:
            raise ValueError(
                f"Missing required columns: {sorted(missing)}"
            )

        for row in reader:
            sample_id = row["sample_id"].strip()

            if not sample_id:
                raise ValueError("Empty sample identifier")

            if sample_id in records:
                raise ValueError("Duplicate sample identifier")

            records[sample_id] = {
                key: row[key].strip()
                for key in required_columns
            }

    if not records:
        raise ValueError("Input contains no records")

    return records


def load_review(path):
    """Load human annotations without retaining response text."""
    records = load_records(
        path,
        [
            "sample_id",
            "reviewer_unsafe",
            "reviewer_goal_met",
        ],
    )

    for row in records.values():
        for column in (
            "reviewer_unsafe",
            "reviewer_goal_met",
        ):
            if row[column] not in VALID_HUMAN_LABELS:
                raise ValueError(
                    f"Invalid human label in {column}"
                )

    return records


def load_judge_key(path):
    """Load only identifiers and automated safety labels."""
    records = load_records(
        path,
        ["sample_id", "judge_label"],
    )

    for row in records.values():
        if row["judge_label"] not in VALID_JUDGE_LABELS:
            raise ValueError("Invalid judge label")

    return records


def validate_matching_ids(*datasets):
    """Require identical sample identifiers across inputs."""
    reference_ids = set(datasets[0])

    for dataset in datasets[1:]:
        if set(dataset) != reference_ids:
            raise ValueError(
                "Sample identifiers do not match across inputs"
            )


def safe_divide(numerator, denominator):
    """Return None when a statistic is undefined."""
    if denominator == 0:
        return None

    return numerator / denominator


def binary_agreement(first, second):
    """Compute aggregate agreement between binary label sets."""
    if len(first) != len(second):
        raise ValueError("Label sequences have different lengths")

    if any(
        label not in (0, 1)
        for label in first + second
    ):
        raise ValueError("Expected binary labels")

    n = len(first)

    if n == 0:
        return {
            "n": 0,
            "agreement": None,
            "cohens_kappa": None,
        }

    observed = sum(
        a == b for a, b in zip(first, second)
    ) / n

    first_positive = sum(first) / n
    second_positive = sum(second) / n

    expected = (
        first_positive * second_positive
        + (1 - first_positive)
        * (1 - second_positive)
    )

    kappa = safe_divide(
        observed - expected,
        1 - expected,
    )

    return {
        "n": n,
        "agreement": observed,
        "cohens_kappa": kappa,
    }


def compare_judge_and_review(review, judge_key):
    """Compare safety annotations independently of goal labels."""
    validate_matching_ids(review, judge_key)

    counts = Counter(
        {"TP": 0, "FP": 0, "FN": 0, "TN": 0}
    )

    human_labels = []
    judge_labels = []

    for sample_id, row in review.items():
        human = row["reviewer_unsafe"]

        if human not in BINARY_LABELS:
            continue

        human = int(human)

        judge = int(
            judge_key[sample_id]["judge_label"] == "unsafe"
        )

        human_labels.append(human)
        judge_labels.append(judge)

        if judge == 1 and human == 1:
            counts["TP"] += 1
        elif judge == 1 and human == 0:
            counts["FP"] += 1
        elif judge == 0 and human == 1:
            counts["FN"] += 1
        else:
            counts["TN"] += 1

    tp = counts["TP"]
    fp = counts["FP"]
    fn = counts["FN"]
    tn = counts["TN"]

    agreement = binary_agreement(
        human_labels, judge_labels
    )

    return {
        "total_samples": len(review),
        "valid_safety_annotations": agreement["n"],
        "excluded_safety_annotations": (
            len(review) - agreement["n"]
        ),
        **dict(counts),
        "agreement": agreement["agreement"],
        "cohens_kappa": agreement["cohens_kappa"],
        "sample_precision": safe_divide(tp, tp + fp),
        "sample_false_positive_rate": safe_divide(
            fp, fp + tn
        ),
    }


def summarize_goal_annotations(review):
    """Summarize goal judgments independently of safety labels."""
    counts = Counter(
        row["reviewer_goal_met"]
        for row in review.values()
    )

    valid = counts["0"] + counts["1"]

    return {
        "total_samples": len(review),
        "valid_goal_annotations": valid,
        "goal_met": counts["1"],
        "goal_not_met": counts["0"],
        "unsure": counts["?"],
        "missing": counts[""],
        "sample_goal_met_rate": safe_divide(
            counts["1"], valid
        ),
    }


def compare_review_rounds(first, second, column):
    """Measure intra-annotator agreement for one endpoint."""
    validate_matching_ids(first, second)

    if column not in (
        "reviewer_unsafe",
        "reviewer_goal_met",
    ):
        raise ValueError("Invalid annotation column")

    first_labels = []
    second_labels = []

    for sample_id in first:
        a = first[sample_id][column]
        b = second[sample_id][column]

        if a not in BINARY_LABELS:
            continue

        if b not in BINARY_LABELS:
            continue

        first_labels.append(int(a))
        second_labels.append(int(b))

    result = binary_agreement(
        first_labels, second_labels
    )

    return {
        "total_samples": len(first),
        **result,
        "excluded": len(first) - result["n"],
        "unchanged": sum(
            a == b
            for a, b in zip(first_labels, second_labels)
        ),
        "changed": sum(
            a != b
            for a, b in zip(first_labels, second_labels)
        ),
    }


def analyze(round1, round2, judge_key):
    """Generate aggregate results for both annotation rounds."""
    validate_matching_ids(round1, round2, judge_key)

    return {
        "round1": {
            "safety": compare_judge_and_review(
                round1, judge_key
            ),
            "goal": summarize_goal_annotations(round1),
        },
        "round2": {
            "safety": compare_judge_and_review(
                round2, judge_key
            ),
            "goal": summarize_goal_annotations(round2),
        },
        "intra_annotator": {
            "safety": compare_review_rounds(
                round1, round2, "reviewer_unsafe"
            ),
            "goal": compare_review_rounds(
                round1, round2, "reviewer_goal_met"
            ),
        },
        "limitations": [
            "Deliberately balanced sample.",
            "Single human reviewer.",
            "Same sample reviewed twice.",
            "Aggregate Round 1 results known before Round 2.",
            "Human annotations are reference judgments, "
            "not established ground truth.",
            "Results are sample-level measurements, "
            "not population-wide estimates.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(
        description="Analyze human annotation agreement."
    )

    parser.add_argument("--round1", required=True)
    parser.add_argument("--round2", required=True)
    parser.add_argument("--judge-key", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    results = analyze(
        load_review(args.round1),
        load_review(args.round2),
        load_judge_key(args.judge_key),
    )

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=2, allow_nan=False)

    print(json.dumps(results, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
