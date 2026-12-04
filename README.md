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
| V1.1    | Zero-shot prompting                      | Completed            |
| V1.2    | Few-shot prompting                       | Pending verification |
| V1.3    | Role and instruction-based prompting     | Pending              |
| V1.4    | Prompt evaluation and comparison         | Pending              |
| V2.0    | Integrated CLI and final documentation   | Pending              |

## Architecture

Customer Complaint
|
v
Prompt Strategy Selection
|
+-- Zero-Shot Prompt
|
+-- Few-Shot Prompt
|
v
Ollama LLM
|
v
Category Validation
|
v
Complaint Classification

## Prompt Engineering Techniques

### Zero-Shot Prompting

Classifies complaints without providing examples.

The prompt contains:

- Task instruction
- Supported categories
- Expected output format
- Customer complaint

### Few-Shot Prompting

Classifies complaints using labelled examples supplied
within the prompt.

The prompt contains:

- Task instruction
- Supported categories
- Six labelled examples
- Expected output format
- Customer complaint

Few-shot prompting guides the model without modifying
its weights or requiring additional training.

## Prompt Strategy Comparison

| Attribute           | Zero-Shot       | Few-Shot        |
|---------------------|-----------------|-----------------|
| Examples            | None            | Six             |
| Prompt size         | Smaller         | Larger          |
| Context consumption | Lower           | Higher          |
| Additional training | Not required    | Not required    |
| Accuracy            | To be evaluated | To be evaluated |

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

zero_shot: BILLING
few_shot: BILLING
```

## Run Tests

```bash
uv run pytest -v
```

## Dataset

- 12 synthetic evaluation complaints.
- Six complaint categories.
- Six separate few-shot prompt examples.

## Limitations

- Classification accuracy depends on the LLM and prompt.
- Temperature zero does not guarantee deterministic output.
- Few-shot prompting increases input token consumption.
- Few-shot prompting does not guarantee improved accuracy.
- Ambiguous complaints may be incorrectly classified.
- Invalid categories are returned as UNKNOWN.
- Mocked unit tests do not measure actual LLM accuracy.

## Scope

This is a local learning POC focused on prompt engineering.
It does not process real customer information or perform
actual complaint routing.
