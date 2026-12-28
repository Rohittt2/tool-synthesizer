
def detect_risks(operation):
    """
    Detect potentially risky API operations.
    """

    method = operation.get("method", "").upper()
    path = operation.get("path", "").lower()

    operation_id = operation.get("operationId") or ""
    summary = operation.get("summary") or ""
    description = operation.get("description") or ""

    text = f"{path} {operation_id} {summary} {description}".lower()

    risk_flags = []

    # Destructive operations
    destructive_keywords = [
        "delete", "remove", "destroy", "drop"
    ]

    if method == "DELETE" or any(
        word in text for word in destructive_keywords
    ):
        risk_flags.append("destructive")

    # Financial operations
    financial_keywords = [
        "payment", "pay", "transaction",
        "transfer", "refund", "billing",
        "invoice", "withdraw", "deposit"
    ]

    if any(word in text for word in financial_keywords):
        risk_flags.append("financial")

    # Personal data operations
    personal_data_keywords = [
        "user", "customer", "profile",
        "personal", "email", "phone",
        "address", "password", "identity",
        "private", "account"
    ]

    if any(word in text for word in personal_data_keywords):
        risk_flags.append("personal_data")

    return {
        "risk_flags": risk_flags,
        "requires_confirmation": len(risk_flags) > 0
    }
