import ollama

from src.prompts import (
    CATEGORIES,
    zero_shot_prompt,
    few_shot_prompt,
    role_based_prompt,
    instruction_based_prompt,
)

PROMPTS = {
    "zero_shot": zero_shot_prompt,
    "few_shot": few_shot_prompt,
    "role_based": role_based_prompt,
    "instruction_based": instruction_based_prompt,
}


class ComplaintClassifier:

    def __init__(self, model: str = "llama3.2:3b"):
        self.model = model

    def classify(
            self,
            complaint: str,
            strategy: str = "zero_shot",
    ) -> str:
        prompt = PROMPTS[strategy](complaint)

        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={"temperature": 0}
        )

        category = response.message.content.strip().upper()

        return category if category in CATEGORIES else "UNKNOWN"
