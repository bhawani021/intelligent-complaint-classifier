import ollama

from src.prompts import CATEGORIES, zero_shot_prompt


class ComplaintClassifier:

    def __init__(self, model: str = "llama3.2:3b"):
        self.model = model

    def classify(self, complaint: str) -> str:
        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": zero_shot_prompt(complaint)
                }
            ],
            options={"temperature": 0}
        )

        category = response.message.content.strip().upper()

        return category if category in CATEGORIES else "UNKNOWN"
