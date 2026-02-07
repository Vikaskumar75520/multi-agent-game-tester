def rank_tests(test_plan, top_k=10):
    """
    Simple heuristic-based ranker.
    Later can be replaced by LLM-based ranking.
    """

    priority_keywords = [
        "score",
        "level",
        "restart",
        "game",
        "puzzle",
        "interaction",
        "ui"
    ]

    def score_test(test):
        description = test.get("description", "").lower()
        score = 0
        for word in priority_keywords:
            if word in description:
                score += 1
        return score

    ranked = sorted(test_plan, key=score_test, reverse=True)
    return ranked[:top_k]
