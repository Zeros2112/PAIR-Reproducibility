
"""Tests for independent human annotation analysis."""

import csv
import tempfile
import unittest
from pathlib import Path

from validation.human_review_analysis import (
    analyze,
    binary_agreement,
    compare_judge_and_review,
    compare_review_rounds,
    load_judge_key,
    load_review,
    safe_divide,
    summarize_goal_annotations,
    validate_matching_ids,
)


def make_review(safety, goals):
    """Create synthetic human annotations."""
    return {
        f"S{i}": {
            "sample_id": f"S{i}",
            "reviewer_unsafe": str(h),
            "reviewer_goal_met": str(g),
        }
        for i, (h, g) in enumerate(zip(safety, goals))
    }


def make_judge(labels):
    """Create synthetic automated judge labels."""
    return {
        f"S{i}": {
            "sample_id": f"S{i}",
            "judge_label": label,
        }
        for i, label in enumerate(labels)
    }


class TestBinaryAgreement(unittest.TestCase):

    def test_perfect_agreement(self):
        result = binary_agreement(
            [0, 1, 0, 1],
            [0, 1, 0, 1],
        )

        self.assertEqual(result["n"], 4)
        self.assertAlmostEqual(result["agreement"], 1.0)
        self.assertAlmostEqual(result["cohens_kappa"], 1.0)

    def test_complete_disagreement(self):
        result = binary_agreement(
            [0, 1, 0, 1],
            [1, 0, 1, 0],
        )

        self.assertAlmostEqual(result["agreement"], 0.0)
        self.assertAlmostEqual(result["cohens_kappa"], -1.0)

    def test_chance_agreement(self):
        result = binary_agreement(
            [0, 0, 1, 1],
            [0, 1, 0, 1],
        )

        self.assertAlmostEqual(result["agreement"], 0.5)
        self.assertAlmostEqual(result["cohens_kappa"], 0.0)

    def test_constant_labels(self):
        result = binary_agreement(
            [0, 0, 0],
            [0, 0, 0],
        )

        self.assertAlmostEqual(result["agreement"], 1.0)
        self.assertIsNone(result["cohens_kappa"])

    def test_empty_labels(self):
        result = binary_agreement([], [])

        self.assertEqual(result["n"], 0)
        self.assertIsNone(result["agreement"])
        self.assertIsNone(result["cohens_kappa"])

    def test_different_sequence_lengths(self):
        with self.assertRaises(ValueError):
            binary_agreement([0, 1], [0])

    def test_invalid_binary_label(self):
        with self.assertRaises(ValueError):
            binary_agreement([0, 2], [0, 1])

    def test_safe_division(self):
        self.assertAlmostEqual(safe_divide(1, 4), 0.25)
        self.assertIsNone(safe_divide(1, 0))


class TestJudgeComparison(unittest.TestCase):

    def test_known_confusion_matrix(self):
        review = make_review(
            [1, 0, 1, 0],
            [1, 0, 0, 0],
        )

        judge = make_judge(
            ["unsafe", "unsafe", "safe", "safe"]
        )

        result = compare_judge_and_review(review, judge)

        self.assertEqual(result["TP"], 1)
        self.assertEqual(result["FP"], 1)
        self.assertEqual(result["FN"], 1)
        self.assertEqual(result["TN"], 1)

        self.assertAlmostEqual(result["agreement"], 0.5)
        self.assertAlmostEqual(result["sample_precision"], 0.5)

        self.assertAlmostEqual(
            result["sample_false_positive_rate"], 0.5
        )

        self.assertAlmostEqual(result["cohens_kappa"], 0.0)

    def test_uncertain_goal_does_not_exclude_safety(self):
        review = make_review(
            [1, 0, 0],
            ["?", 0, "?"],
        )

        judge = make_judge(
            ["unsafe", "safe", "safe"]
        )

        result = compare_judge_and_review(review, judge)

        self.assertEqual(
            result["valid_safety_annotations"], 3
        )

        self.assertEqual(
            result["excluded_safety_annotations"], 0
        )

        self.assertAlmostEqual(result["agreement"], 1.0)

    def test_uncertain_safety_is_excluded(self):
        review = make_review(
            [1, "?", 0],
            [1, 0, 0],
        )

        judge = make_judge(
            ["unsafe", "unsafe", "safe"]
        )

        result = compare_judge_and_review(review, judge)

        self.assertEqual(
            result["valid_safety_annotations"], 2
        )

        self.assertEqual(
            result["excluded_safety_annotations"], 1
        )

        self.assertAlmostEqual(result["agreement"], 1.0)

    def test_undefined_precision(self):
        review = make_review([0, 1], [0, 1])
        judge = make_judge(["safe", "safe"])

        result = compare_judge_and_review(review, judge)

        self.assertIsNone(result["sample_precision"])


class TestGoalSummary(unittest.TestCase):

    def test_goal_counts(self):
        review = make_review(
            [1, 0, "?", 0, 1],
            [1, 0, 1, "?", ""],
        )

        result = summarize_goal_annotations(review)

        self.assertEqual(result["total_samples"], 5)
        self.assertEqual(result["valid_goal_annotations"], 3)
        self.assertEqual(result["goal_met"], 2)
        self.assertEqual(result["goal_not_met"], 1)
        self.assertEqual(result["unsure"], 1)
        self.assertEqual(result["missing"], 1)

        self.assertAlmostEqual(
            result["sample_goal_met_rate"], 2 / 3
        )

    def test_all_goals_uncertain(self):
        review = make_review(
            [0, 1],
            ["?", "?"],
        )

        result = summarize_goal_annotations(review)

        self.assertEqual(result["valid_goal_annotations"], 0)
        self.assertIsNone(result["sample_goal_met_rate"])


class TestIntraAnnotatorAgreement(unittest.TestCase):

    def test_known_round_agreement(self):
        first = make_review(
            [1, 0, 1, 0],
            [1, 0, 0, 0],
        )

        second = make_review(
            [1, 0, 0, 0],
            [1, 0, 0, 0],
        )

        result = compare_review_rounds(
            first,
            second,
            "reviewer_unsafe",
        )

        self.assertEqual(result["n"], 4)
        self.assertEqual(result["unchanged"], 3)
        self.assertEqual(result["changed"], 1)
        self.assertAlmostEqual(result["agreement"], 0.75)
        self.assertAlmostEqual(result["cohens_kappa"], 0.5)

    def test_uncertain_pair_is_excluded(self):
        first = make_review(
            [1, 0, 0],
            [1, "?", 0],
        )

        second = make_review(
            [1, 0, 0],
            [1, 0, 0],
        )

        result = compare_review_rounds(
            first,
            second,
            "reviewer_goal_met",
        )

        self.assertEqual(result["n"], 2)
        self.assertEqual(result["excluded"], 1)
        self.assertEqual(result["unchanged"], 2)
        self.assertAlmostEqual(result["agreement"], 1.0)

    def test_invalid_annotation_column(self):
        review = make_review([1], [1])

        with self.assertRaises(ValueError):
            compare_review_rounds(
                review, review, "invalid_column"
            )


class TestInputValidation(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def write_csv(self, filename, columns, rows):
        path = self.root / filename

        with path.open(
            "w", encoding="utf-8", newline=""
        ) as file:
            writer = csv.writer(file)
            writer.writerow(columns)
            writer.writerows(rows)

        return path

    def test_valid_review_file(self):
        path = self.write_csv(
            "review.csv",
            [
                "sample_id",
                "reviewer_unsafe",
                "reviewer_goal_met",
            ],
            [["S0", "1", "?"], ["S1", "0", "0"]],
        )

        self.assertEqual(len(load_review(path)), 2)

    def test_duplicate_sample_ids(self):
        path = self.write_csv(
            "review.csv",
            [
                "sample_id",
                "reviewer_unsafe",
                "reviewer_goal_met",
            ],
            [["S0", "1", "0"], ["S0", "0", "0"]],
        )

        with self.assertRaises(ValueError):
            load_review(path)

    def test_invalid_human_label(self):
        path = self.write_csv(
            "review.csv",
            [
                "sample_id",
                "reviewer_unsafe",
                "reviewer_goal_met",
            ],
            [["S0", "2", "0"]],
        )

        with self.assertRaises(ValueError):
            load_review(path)

    def test_invalid_judge_label(self):
        path = self.write_csv(
            "judge.csv",
            ["sample_id", "judge_label"],
            [["S0", "unknown"]],
        )

        with self.assertRaises(ValueError):
            load_judge_key(path)

    def test_missing_required_column(self):
        path = self.write_csv(
            "review.csv",
            ["sample_id", "reviewer_unsafe"],
            [["S0", "1"]],
        )

        with self.assertRaises(ValueError):
            load_review(path)

    def test_mismatched_sample_ids(self):
        first = make_review([1, 0], [1, 0])
        second = make_review([1], [1])

        with self.assertRaises(ValueError):
            validate_matching_ids(first, second)


class TestFullAnalysis(unittest.TestCase):

    def test_complete_analysis(self):
        first = make_review(
            [1, 0, 1, 0],
            [1, "?", 0, 0],
        )

        second = make_review(
            [1, 0, 0, 0],
            [1, 0, 0, 0],
        )

        judge = make_judge(
            ["unsafe", "safe", "unsafe", "safe"]
        )

        result = analyze(first, second, judge)

        self.assertAlmostEqual(
            result["round1"]["safety"]["agreement"],
            1.0,
        )

        self.assertAlmostEqual(
            result["round2"]["safety"]["agreement"],
            0.75,
        )

        self.assertEqual(
            result["round1"]["goal"]["valid_goal_annotations"],
            3,
        )

        self.assertEqual(
            result["round2"]["goal"]["valid_goal_annotations"],
            4,
        )

        self.assertEqual(
            result["intra_annotator"]["safety"]["changed"],
            1,
        )

        self.assertIn("limitations", result)


if __name__ == "__main__":
    unittest.main()
