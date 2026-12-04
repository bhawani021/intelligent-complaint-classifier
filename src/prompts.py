CATEGORIES = (
    "BILLING",
    "FRAUD",
    "TECHNICAL",
    "LOAN",
    "SERVICE",
    "PAYMENTS"
)

def zero_shot_prompt(complaint: str) -> str:
    return f"""
Classify the following banking customer complain.

Categories: {", ".join(CATEGORIES)}

Return only the category name.

Complaint: {complaint}
""".strip()