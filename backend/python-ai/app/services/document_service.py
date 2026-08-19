import re

DOCUMENT_TYPES = {
    "bank_statement": [
        "bank statement",
        "account statement",
        "transaction date",
        "withdrawal",
        "deposit",
        "debit",
        "credit",
        "closing balance",
    ],
    "credit_card_statement": [
        "credit card",
        "card statement",
        "minimum amount due",
        "total amount due",
        "payment due date",
        "credit limit",
    ],
    "receipt": [
        "receipt",
        "subtotal",
        "cash",
        "change",
        "thank you",
    ],
    "invoice": [
        "invoice",
        "invoice number",
        "billing address",
        "shipping address",
        "tax invoice",
    ],
    "bill": [
        "bill",
        "amount due",
        "due date",
        "billing period",
    ],
    "salary_slip": [
        "salary",
        "basic salary",
        "gross salary",
        "net salary",
        "earnings",
        "deductions",
    ],
}


def classify_document(text: str) -> dict:
    normalized_text = text.lower()

    scores = {}

    for document_type, keywords in DOCUMENT_TYPES.items():
        score = 0

        for keyword in keywords:
            if keyword.lower() in normalized_text:
                score += 1

        scores[document_type] = score

    detected_type = max(scores, key=scores.get)

    if scores[detected_type] == 0:
        detected_type = "unknown"

    confidence = 0

    if detected_type != "unknown":
        matched_score = scores[detected_type]
        keyword_count = len(DOCUMENT_TYPES[detected_type])

        confidence = round((matched_score / keyword_count) * 100, 2)

    return {
        "document_type": detected_type,
        "confidence": confidence,
        "scores": scores,
    }
