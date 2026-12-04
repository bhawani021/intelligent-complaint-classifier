import json
from pathlib import Path

import pytest


@pytest.fixture
def complaints() -> list[dict[str, str]]:
    return json.loads(
        Path("data/complaints.json").read_text()
    )


def test_dataset_size(complaints):
    assert len(complaints) == 12


def test_unique_ids(complaints):
    ids = [item["id"] for item in complaints]
    assert len(ids) == len(set(ids))


def test_valid_categories(complaints):
    categories = {
        "BILLING",
        "FRAUD",
        "TECHNICAL",
        "LOAN",
        "SERVICE",
        "PAYMENTS",
    }

    assert {
        item["category"] for item in complaints
    } == categories


def test_non_empty_complaints(complaints):
    assert all(
        item["complaint"].strip()
        for item in complaints
    )