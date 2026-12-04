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
| V1.3    | Role and instruction-based prompting     | Completed            |
| V1.4    | Prompt evaluation and comparison         | Pending verification |
| V2.0    | Integrated CLI and final documentation   | Pending              |

## Architecture

```mermaid
flowchart TD
    A["1. Customer Complaint"] --> B["2. Prompt Strategy Selection"]

    B --> C1["Zero-Shot"]
    B --> C2["Few-Shot"]
    B --> C3["Role-Based"]
    B --> C4["Instruction-Based"]

    C1 --> D["3. Ollama - llama3.2:3b"]
    C2 --> D
    C3 --> D
    C4 --> D

    D --> E{"4. Valid Category?"}

    E -->|Yes| F["5. Complaint Classification"]
    E -->|No| G["5. UNKNOWN"]

    style D fill:#fff3e0,stroke:#f57c00,color:#000
```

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

## Prompt Evaluation

The evaluation engine measures the performance of each
prompting strategy against a labelled synthetic dataset.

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

### Evaluation Methodology

- Use the same dataset for all prompting strategies.
- Use the same LLM and temperature configuration.
- Keep few-shot examples separate from evaluation complaints.
- Warm up the model before evaluation.
- Measure classification latency.
- Capture incorrectly classified complaints.
- Rank strategies by accuracy, then latency.

### Evaluation Results

Evaluation results are generated by running:

```bash
uv run python evaluate.py
```

Results are stored in:

```text
data/evaluation_results.json
```

The generated report contains accuracy, correct and
incorrect predictions, invalid outputs, average latency
and failed cases for each prompting strategy.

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
│   └── test_evaluator.py
├── main.py
├── evaluate.py
├── pyproject.toml
├── uv.lock
└── README.md
```

The evaluation_results.json file is generated after
executing evaluate.py.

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

## Run Evaluation

```bash
uv run python evaluate.py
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
- 48 measured LLM inference calls per evaluation.

## Limitations

- Classification accuracy depends on the LLM and prompt.
- Temperature zero does not guarantee deterministic output.
- Few-shot prompting increases input token consumption.
- Assigning a role does not guarantee domain expertise.
- Prompt instructions do not guarantee rule compliance.
- Ambiguous complaints may be incorrectly classified.
- Invalid categories are returned as UNKNOWN.
- The evaluation dataset is small and synthetic.
- Latency depends on hardware and model runtime.
- Mocked unit tests do not measure actual LLM accuracy.
- Evaluation results are not production accuracy guarantees.

## Scope

This is a local learning POC focused on prompt engineering.
It does not process real customer information or perform
actual complaint routing.
