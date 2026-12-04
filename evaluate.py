import json
from pathlib import Path

from src.classifier import ComplaintClassifier, PROMPTS
from src.evaluator import PromptEvaluator

def main():
    complaints = json.loads(
        Path("data/complaints.json").read_text()
    )

    classifier = ComplaintClassifier()
    evaluator = PromptEvaluator(classifier)

    classifier.classify("My card was charged twice.")

    results = []

    for strategy in PROMPTS:
        print(f"Evaluation: {strategy}", flush=True)
        results.append(
            evaluator.evaluate(complaints, strategy)
        )

    results.sort(
        key=lambda result: (
            -result["accuracy"], result["average_latency_ms"]
        )
    )

    print("\nPrompt Evaluation Results\n")

    for result in results:
        print(
            f"{result['strategy']:20} | "
            f"Accuracy: {result['accuracy']:6.2f}% | "
            f"Correct: {result['correct']:2} | "
            f"Incorrect: {result['incorrect']:2} | "
            f"Invalid: {result['invalid']:2} | "
            f"Latency: {result['average_latency_ms']:.2f} ms"
        )

    print(f"\nBest Strategy: {results[0]['strategy']}")

    Path("data/evaluation_results.json").write_text(
        json.dumps(results, indent=2)
    )

if __name__ == '__main__':
    main()



