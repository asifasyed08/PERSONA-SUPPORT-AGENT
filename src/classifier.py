def detect_persona(message):

    msg = message.lower()

    technical = [
        "api",
        "logs",
        "database",
        "integration",
        "endpoint",
        "authentication",
        "configuration"
    ]

    frustrated = [
        "frustrated",
        "angry",
        "nothing works",
        "terrible",
        "urgent"
    ]

    business = [
        "impact",
        "timeline",
        "operations",
        "revenue",
        "customers"
    ]

    if any(word in msg for word in technical):
        return "Technical Expert"

    if any(word in msg for word in frustrated):
        return "Frustrated User"

    if any(word in msg for word in business):
        return "Business Executive"

    return "Frustrated User"