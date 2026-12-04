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
| V1.0    | Project foundation and synthetic dataset | Pending verification |
| V1.1    | Zero-shot prompting                      | Pending              |
| V1.2    | Few-shot prompting                       | Pending              |
| V1.3    | Role and instruction-based prompting     | Pending              |
| V1.4    | Prompt evaluation and comparison         | Pending              |
| V2.0    | Integrated CLI and final documentation   | Pending              |

## Setup

```bash
uv sync
ollama pull llama3.2:3b
```

## Run Application

```bash
uv run python main.py
```

## Run Tests

```bash
uv run pytest -v
```

## Dataset

The initial dataset contains 12 synthetic banking
complaints across six categories.

## Scope

This project is a local learning POC focused on prompt
engineering. It does not process real customer information
or perform actual complaint routing.

RAG, vector databases, agentic AI, fine-tuning and
production integrations are excluded.
