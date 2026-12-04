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
| V1.2    | Few-shot prompting                       | Completed            |
| V1.3    | Role and instruction-based prompting     | Pending verification |
| V1.4    | Prompt evaluation and comparison         | Pending              |
| V2.0    | Integrated CLI and final documentation   | Pending              |

## Architecture

Customer Complaint
|
v
Prompt Strategy Selection
|
+-- Zero-Shot Prompt
+-- Few-Shot Prompt
+-- Role-Based Prompt
+-- Instruction-Based Prompt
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

- Task instruction
- Supported categories
- Expected output format
- Customer complaint

### Few-Shot Prompting

Classifies complaints using labelled examples.

- Task instruction
- Supported categories
- Six labelled examples
- Expected output format
- Customer complaint

### Role-Based Prompting

Assigns a domain-specific role to the LLM.

- Banking classification specialist role
- Task instruction
- Supported categories
- Expected output format
- Customer complaint

### Instruction-Based Prompting

Provides explicit classification rules and constraints.

- Category definitions
- Classification rules
- Category prioritization
- UNKNOWN fallback
- Expected output format
- Customer complaint

## Prompt Strategy Comparison

| Strategy          | Primary Technique              | Examples |
|-------------------|--------------------------------|----------|
| Zero-Shot         | Basic task instruction         | None     |
| Few-Shot          | Learning from examples         | Six      |
| Role-Based        | Domain-specific role           | None     |
| Instruction-Based | Explicit rules and constraints | None     |

Actual classification accuracy will be measured in V1.4.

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
Enter customer complaint: Someone used my card without permission.

zero_shot: FRAUD
few_shot: FRAUD
role_based: FRAUD
instruction_based: FRAUD
```

## Run Tests

```bash
uv run pytest -v
```

## Dataset

- 12 synthetic evaluation complaints.
- Six complaint categories.
- Six separate few-shot prompt examples.
- Four prompting strategies.

## Limitations

- Classification accuracy depends on the LLM and prompt.
- Temperature zero does not guarantee deterministic output.
- Few-shot prompting increases input token consumption.
- Assigning a role does not guarantee domain expertise.
- Prompt instructions do not guarantee rule compliance.
- Ambiguous complaints may be incorrectly classified.
- Invalid categories are returned as UNKNOWN.
- Mocked unit tests do not measure actual LLM accuracy.

## Scope

This is a local learning POC focused on prompt engineering.
It does not process real customer information or perform
actual complaint routing.
