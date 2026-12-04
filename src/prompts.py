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

def role_based_prompt(complain: str) -> str:
    return f"""
You are an experienced banking customer complaint
classification specialist.

Classify the following banking customer complain

Category: {",".join(CATEGORIES)}

Return only the category name.

Complaint: {complain}
""".strip()

def instruction_based_prompt(complaint: str) -> str:
    return f"""
Classify the following banking customer complaint.

Classification rules:

BILLING: Incorrect charges, duplicate charges or fees.
FRAUD: Unauthorized transactions or suspicious activity.
TECHNICAL: Login failures, application or system errors.
LOAN: Loan applications, approvals or interest rates.
SERVICE: Staff behaviour or poor customer support.
PAYMENTS: Failed, delayed or missing money transfers.

Instructions:

1. Identify the primary complaint.
2. Select exactly one category.
3. Prioritize FRAUD for unauthorized transactions.
4. Do not invent new categories.
5. Return UNKNOWN if no category applies.
6. Return only the category name.

Complaint: {complaint}
""".strip()