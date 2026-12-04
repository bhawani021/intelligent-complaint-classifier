# Intelligent Customer Complaint Classifier

An AI-powered banking complaint classifier using Python and
Ollama, exploring different prompt engineering techniques
to improve complaint classification accuracy and routing.

## Business Problem

Incorrect customer complaint classification causes delayed
resolution, operational inefficiencies and regulatory risks.

## Learning Objectives

- Zero-shot prompting
- Few-shot prompting
- Role-based prompting
- Instruction-based prompting
- Prompt optimization
- Prompt evaluation

## Technology Stack

- Python 3.13.3
- uv
- Ollama
- llama3.2:3b
- Pytest

## Complaint Categories

| Category  | Description                   |
|-----------|-------------------------------|
| BILLING   | Incorrect charges and fees    |
| FRAUD     | Unauthorized transactions     |
| TECHNICAL | Application and system issues |
| LOAN      | Loan-related complaints       |
| SERVICE   | Customer service issues       |
| PAYMENTS  | Payment and transfer issues   |

## Implementation Roadmap

| Version | Deliverable                              | Status               |
|---------|------------------------------------------|----------------------|
| V1.0    | Project foundation and synthetic dataset | Completed            |
| V1.1    | Zero-shot prompting                      | Pending verification |
| V1.2    | Few-shot prompting                       | Pending              |
| V1.3    | Role and instruction-based prompting     | Pending              |
| V1.4    | Prompt evaluation and comparison         | Pending              |
| V2.0    | Integrated CLI and final documentation   | Pending              |

## Architecture

Customer Complaint
|
v
Zero-Shot Prompt
|
v
Ollama LLM
|
v
Category Validation
|
v
Complaint Classification

## Zero-Shot Prompting

Zero-shot prompting instructs an LLM to perform a task
without providing examples.

The prompt contains:

- Task instruction
- Supported categories
- Expected output format
- Customer complaint

The classifier normalizes the response and returns UNKNOWN
when the output is not a supported category.

## Project Structure

```text
intelligent-complaint-classifier/
├── data/
│   └── complaints.json
├── src/
│   ├── __init__.py
│   ├── prompts.py
│   └── classifier.py
├── tests/
│   ├── test_dataset.py
│   └── test_classifier.py
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Setup

```bash
uv sync
ollama pull llama3.2:3b
```

## Run Application

```bash
uv run python main.py
```

## Example

```text
Enter customer complaint: My credit card was charged twice.
Category: BILLING
```

## Run Tests

```bash
uv run pytest -v
```

## Dataset

12 synthetic banking complaints across six categories.

## Limitations

- Classification accuracy depends on the LLM and prompt.
- Temperature zero does not guarantee deterministic output.
- Ambiguous complaints may be incorrectly classified.
- Category validation does not guarantee classification accuracy.
- Mocked unit tests do not measure actual LLM accuracy.

## Scope

This is a local learning POC focused on prompt engineering.
It does not process real customer information or perform
actual complaint routing.
