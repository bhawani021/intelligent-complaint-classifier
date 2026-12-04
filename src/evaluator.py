from time import perf_counter
from typing import Any

from src.classifier import ComplaintClassifier

class PromptEvaluator:

    def __init__(self, classifier: ComplaintClassifier):
        self.classifier = classifier

    def evaluate(
            self,
            complaints: list[dict[str, Any]],
            strategy: str,
    ) -> dict[str, Any]:

        correct = 0
        invalid = 0
        total_latency = 0.0
        failed_cases = []

        for item in complaints:
            start = perf_counter()

            predicted = self.classifier.classify(item["complaint"], strategy)

            end = perf_counter()
            latency = end - start
            total_latency += latency

            expected = item["category"]

            if predicted == expected:
                correct += 1
            else:
                failed_cases.append({
                    "complaint": item["complaint"],
                    "predicted": predicted,
                    "expected": expected
                })

            if predicted == "UNKNOWN":
                invalid += 1

        total = len(complaints)
        incorrect = total - correct
        average_latency_ms = round(
            total_latency / total * 1000, 2
        ) if total else 0

        return {
            "strategy": strategy,
            "total": total,
            "correct": correct,
            "incorrect": incorrect,
            "invalid": invalid,
            "accuracy": round(correct/total * 100, 2) if total else 0,
            "average_latency_ms": average_latency_ms,
            "avg_latency_ms": average_latency_ms,
            "failed_cases": failed_cases
        }


