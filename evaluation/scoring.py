def score_response(response: str) -> int:
    """
    Simple heuristic quality score (1-5).
    """
    score = 1

    if len(response.split()) > 20:
        score += 1

    if any(word in response.lower() for word in ["because", "therefore", "recommend"]):
        score += 1

    if len(response) > 150:
        score += 1

    if "carrier" in response.lower():
        score += 1

    return min(score, 5)