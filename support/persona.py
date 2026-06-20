def detect_persona(text):

    text = text.lower()

    technical_words = [
        "api",
        "authentication",
        "error",
        "logs",
        "configuration",
        "server",
        "endpoint"
    ]

    frustrated_words = [
        "angry",
        "frustrated",
        "nothing works",
        "terrible",
        "hate"
    ]

    executive_words = [
        "impact",
        "business",
        "revenue",
        "operations",
        "timeline"
    ]

    if any(word in text for word in technical_words):
        return "Technical Expert"

    elif any(word in text for word in frustrated_words):
        return "Frustrated User"

    elif any(word in text for word in executive_words):
        return "Business Executive"

    return "Technical Expert"