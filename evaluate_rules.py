
import json
from pathlib import Path

from code_reviewer import detect_rule_based_issues


DATASET = Path(__file__).parent / "evaluation_dataset.json"


def evaluate_rules():

    test_cases = json.loads(
        DATASET.read_text(encoding="utf-8")
    )

    true_positive = 0
    false_positive = 0
    false_negative = 0
    true_negative = 0

    for case in test_cases:

        issues = detect_rule_based_issues(case["code"])

        actual_match = (
            any(
                case["expected_rule"] in issue.lower()
                for issue in issues
            )
            if case["expected_rule"]
            else False
        )

        expected_match = case["expected_rule"] is not None

        if expected_match and actual_match:
            true_positive += 1
            result = "PASS"

        elif not expected_match and actual_match:
            false_positive += 1
            result = "FALSE POSITIVE"

        elif expected_match and not actual_match:
            false_negative += 1
            result = "FALSE NEGATIVE"

        else:
            true_negative += 1
            result = "PASS"

        print(f"{case['id']} | {case['name']} | {result}")

    total = len(test_cases)

    precision = (
        true_positive / (true_positive + false_positive)
        if true_positive + false_positive else 0
    )

    recall = (
        true_positive / (true_positive + false_negative)
        if true_positive + false_negative else 0
    )

    accuracy = (
        (true_positive + true_negative) / total
        if total else 0
    )

    print("\n--------- EVALUATION RESULTS ---------")
    print("True Positives:", true_positive)
    print("False Positives:", false_positive)
    print("False Negatives:", false_negative)
    print("True Negatives:", true_negative)

    print(f"Precision: {precision:.2%}")
    print(f"Recall: {recall:.2%}")
    print(f"Accuracy: {accuracy:.2%}")


if __name__ == "__main__":
    evaluate_rules()
