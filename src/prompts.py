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

def few_shot_prompt(complaint: str) -> str:
    return f"""
Classify the following backing customer complaint.

Categories: {', '.join(CATEGORIES)}

Examples:

Complain: An unexpected maintenance fee appeared.
Category: BILLING

Complain: I did not authorize the debit car purchase
Category: FRAUD

Complaint: The banking website displays an error.
Category: TECHNICAL

My mortgage application is still pending.
Category: LOAN

Complaint: The branch employee ignored my request.
Category: SERVICE

Complaint: My scheduled bank transfer failed.
Category: PAYMENTS

Return only the category name.

Complaint: {complaint}
Category:
""".strip()