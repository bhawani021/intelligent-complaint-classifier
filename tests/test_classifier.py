from unittest.mock import Mock, patch

from src.classifier import ComplaintClassifier
from src.prompts import (
    CATEGORIES,
    zero_shot_prompt,
    few_shot_prompt,
    role_based_prompt,
    instruction_based_prompt
)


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


def test_few_shot_prompt() -> None:
    complaint = "My credit card was charged twice."
    prompt = few_shot_prompt(complaint)

    assert complaint in prompt
    assert "Examples:" in prompt

    for category in CATEGORIES:
        assert f"Category: {category}" in prompt


@patch("src.classifier.ollama.chat")
def test_few_shot_classification(mock_chat: Mock) -> None:
    mock_chat.return_value.message.content = "BILLING"

    classifier = ComplaintClassifier()
    complaint = "My card was charged twice."

    result = classifier.classify(complaint, "few_shot")

    assert result == "BILLING"

    messages = mock_chat.call_args.kwargs["messages"]

    assert messages[0]["content"] == few_shot_prompt(complaint)


def test_role_based_prompt() -> None:
    complaint = "My card was charged twice."
    prompt = role_based_prompt(complaint)

    assert "specialist" in prompt
    assert complaint in prompt
    assert all(category in prompt for category in CATEGORIES)


def test_instruction_based_prompt() -> None:
    complaint = "Unauthorized transaction."
    prompt = instruction_based_prompt(complaint)

    assert "Classification rules:" in prompt
    assert "Prioritize FRAUD" in prompt
    assert complaint in prompt


@patch("src.classifier.ollama.chat")
def test_role_based_classification(mock_chat: Mock) -> None:
    mock_chat.return_value.message.content = "BILLING"

    classifier = ComplaintClassifier()
    complaint = "Charged twice"

    assert classifier.classify(complaint, "role_based") == "BILLING"

    messages = mock_chat.call_args.kwargs["messages"]

    assert messages[0]["content"] == role_based_prompt(complaint)


@patch("src.classifier.ollama.chat")
def test_instruction_based_classification(mock_chat: Mock) -> None:
    mock_chat.return_value.message.content = "FRAUD"

    classifier = ComplaintClassifier()
    complaint = "Unauthorized payment"

    assert classifier.classify(complaint, "instruction_based") == "FRAUD"

    messages = mock_chat.call_args.kwargs["messages"]

    assert messages[0]["content"] == instruction_based_prompt(complaint)
