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
- Offline Prompt Evaluation Benchmarking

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

## Architecture

```mermaid
flowchart TD
    A["1. User"] --> B["2. CLI Menu"]

    B --> C["Classify Complaint"]
    B --> D["Evaluate All Strategies"]

    C --> E["3. Prompt Strategy Selection"]
    D --> F["Labelled Dataset"]
    F --> E

    E --> G["4. Prompt Engine"]
    G --> H["5. Ollama - llama3.2:3b"]
    H --> I["6. Category Validation"]

    I --> J["Classification Result"]
    I --> K["Evaluation Metrics - Evaluation Mode Only"]

    K --> L["Rank Strategies"]
    L --> M["JSON Evaluation Report"]

    style H fill:#fff3e0,stroke:#f57c00,color:#000
```

## Prompt Engineering Techniques

| Technique | Description | Prompt Components |
|-----------|-------------|-------------------|
| Zero-Shot Prompting | Classifies complaints without examples. | Task instruction, supported categories, expected output format, customer complaint |
| Few-Shot Prompting | Classifies complaints using labelled examples. | Task instruction, supported categories, six labelled examples, expected output format, customer complaint |
| Role-Based Prompting | Assigns a domain-specific role to the LLM. | Banking classification specialist role, task instruction, supported categories, expected output format, customer complaint |
| Instruction-Based Prompting | Provides explicit classification rules and constraints. | Category definitions, classification rules, category prioritization, UNKNOWN fallback, expected output format, customer complaint |

## Prompt Evaluation

The project uses **Offline Prompt Evaluation Benchmarking**
to evaluate classification accuracy and performance.

Predicted categories are compared against predefined
ground truth labels using deterministic Python logic.

### Evaluation Flow

```mermaid
flowchart TD
    A["1. Labelled Complaint Dataset"] --> B["2. Prompt Evaluator"]

    B --> C1["Zero-Shot"]
    B --> C2["Few-Shot"]
    B --> C3["Role-Based"]
    B --> C4["Instruction-Based"]

    C1 --> D["3. Ollama LLM"]
    C2 --> D
    C3 --> D
    C4 --> D

    D --> E["4. Predicted Category"]

    A --> F["5. Compare Expected vs Predicted"]
    E --> F

    F --> G["6. Calculate Evaluation Metrics"]
    G --> H["7. Rank Prompt Strategies"]
    H --> I["8. Save Evaluation Results"]

    style D fill:#fff3e0,stroke:#f57c00,color:#000
```

### Evaluation Techniques

- **Offline evaluation** - Evaluates prompts locally without external services or live requests.
    - Example: Run all prompts against the saved complaint dataset with Ollama.
- **Ground truth-based evaluation** - Compares predictions with predefined correct labels.
    - Example: Compare an `Unauthorized transaction` prediction with the expected `FRAUD` label.
- **Exact match evaluation** - Counts a prediction as correct only when it exactly matches the ground truth.
    - Example: `BILLING` is correct, while `PAYMENTS` is incorrect.
- **Comparative prompt benchmarking** - Runs multiple prompt strategies on the same dataset for comparison.
    - Example: Rank zero-shot, few-shot, role-based, and instruction-based prompts by accuracy.
- **Error analysis** - Captures incorrect predictions for review and prompt improvement.
    - Example: Record a predicted `PAYMENTS` label for a complaint whose expected label is `FRAUD`.
- **Performance benchmarking** - Measures response latency and ranks strategies by speed and accuracy.
    - Example: Compare the average classification latency of each prompt strategy.

### Evaluation Metrics

| Metric          | Description                                    |
|-----------------|------------------------------------------------|
| Accuracy        | Percentage of correct classifications          |
| Correct         | Number of correct predictions                  |
| Incorrect       | Number of incorrect predictions                |
| Invalid         | Number of UNKNOWN predictions                  |
| Average Latency | Average classification time in milliseconds    |
| Failed Cases    | Incorrect predictions with expected categories |

### Accuracy Formula

Accuracy = (Correct Predictions / Total Complaints) × 100

### Average Latency Formula

Average Latency (ms) = (Total Latency / Total Complaints) × 1000

### Evaluation Results

Results are generated by running the evaluation engine
and stored in:

data/evaluation_results.json

The report contains accuracy, correct and incorrect
predictions, invalid outputs, average latency and failed
cases for each prompting strategy.

## Project Structure

```text
intelligent-complaint-classifier/
├── data/
│   ├── complaints.json
│   └── evaluation_results.json
├── src/
│   ├── __init__.py
│   ├── prompts.py
│   ├── classifier.py
│   └── evaluator.py
├── tests/
│   ├── test_dataset.py
│   ├── test_classifier.py
│   ├── test_evaluator.py
│   └── test_main.py
├── main.py
├── evaluate.py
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

### CLI Menu

```text
Intelligent Customer Complaint Classifier

1. Classify complaint
2. Evaluate all prompt strategies
3. Exit
```

### Prompt Strategy Selection

```text
1. zero_shot
2. few_shot
3. role_based
4. instruction_based
5. All strategies
```

### Example Classification

```text
Enter customer complaint: Someone used my card without permission.

zero_shot: FRAUD
few_shot: FRAUD
role_based: FRAUD
instruction_based: FRAUD
```

## Run Evaluation Independently

```bash
uv run python evaluate.py
```

## Run Tests

```bash
uv run pytest -v
```

## Scope

This is a local learning POC focused on prompt engineering.
It does not process real customer information or perform
actual complaint routing.
