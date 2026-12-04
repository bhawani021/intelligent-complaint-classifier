from unittest.mock import Mock

from src.evaluator import PromptEvaluator

COMPLAINTS = [
    {
        "complaint": "Charged twice",
        "category": "BILLING",
    },
    {
        "complaint": "Unauthorized transaction",
        "category": "FRAUD",
    },
]


def test_perfect_accuracy() -> None:
    classifier = Mock()
    classifier.classify.side_effect = ["BILLING", "FRAUD"]

    evaluator = PromptEvaluator(classifier)
    result = evaluator.evaluate(COMPLAINTS, "zero_shot")

    assert result["accuracy"] == 100
    assert result["correct"] == 2
    assert result["incorrect"] == 0


def test_partial_accuracy() -> None:
    classifier = Mock()
    classifier.classify.side_effect = ["BILLING", "PAYMENTS"]

    evaluator = PromptEvaluator(classifier)
    result = evaluator.evaluate(COMPLAINTS, "few_shot")

    assert result["accuracy"] == 50
    assert result["incorrect"] == 1
    assert len(result["failed_cases"]) == 1
    assert result["failed_cases"][0]["expected"] == "FRAUD"


def test_invalid_prediction() -> None:
    classifier = Mock()
    classifier.classify.side_effect = ["UNKNOWN", "FRAUD"]

    evaluator = PromptEvaluator(classifier)
    result = evaluator.evaluate(COMPLAINTS, "role_based")

    assert result["invalid"] == 1
    assert result["incorrect"] == 1
    assert result["accuracy"] == 50


def test_empty_dataset() -> None:
    evaluator = PromptEvaluator(Mock())
    result = evaluator.evaluate([], "instruction_based")

    assert result["accuracy"] == 0
    assert result["avg_latency_ms"] == 0
    assert result["total"] == 0
