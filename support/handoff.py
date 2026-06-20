def create_summary(persona, query, docs):

    return {
        "persona": persona,
        "issue": query,
        "documents_used": [
            doc.metadata.get("source")
            for doc in docs
        ],
        "recommendation":
        "Human review required"
    }