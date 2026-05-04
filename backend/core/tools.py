
def mock_searxng_search(query: str):
    query = query.lower()

    if "crypto" in query:
        return "Bitcoin hits all-time high"
    if "ai" in query:
        return "OpenAI releases powerful new model"
    if "market" in query:
        return "Markets rally after rate cut signals"

    return "Tech world evolving rapidly"
