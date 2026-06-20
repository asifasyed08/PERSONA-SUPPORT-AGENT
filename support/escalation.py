def check_escalation(query, docs):

    query = query.lower()

    if len(docs) == 0:
        return True

    billing_words = [
        "refund",
        "payment",
        "billing",
        "invoice"
    ]

    if any(word in query for word in billing_words):
        return True

    return False