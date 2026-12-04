from unittest.mock import Mock, patch

from src.classifier import ComplaintClassifier
from src.prompts import CATEGORIES, zero_shot_prompt


def test_zero_shot_prompt() -> None:
    complaint = "My card was charged twice."
    prompt = zero_shot_prompt(complaint)

    assert complaint in prompt
    assert all(category in prompt for category in CATEGORIES)


@patch("src.classifier.ollama.chat")
def test_valid_classification(mock_chat: Mock) -> None:
    mock_chat.return_value.message.content = "BILLING"

    classifier = ComplaintClassifier()

    assert classifier.classify("Charged twice") == "BILLING"


@patch("src.classifier.ollama.chat")
def test_normalized_classification(mock_chat: Mock) -> None:
    mock_chat.return_value.message.content = " fraud "

    classifier = ComplaintClassifier()

    assert classifier.classify("Unauthorized payment") == "FRAUD"


@patch("src.classifier.ollama.chat")
def test_invalid_classification(mock_chat: Mock) -> None:
    mock_chat.return_value.message.content = "OTHER"

    classifier = ComplaintClassifier()

    assert classifier.classify("Unknown issue") == "UNKNOWN"
