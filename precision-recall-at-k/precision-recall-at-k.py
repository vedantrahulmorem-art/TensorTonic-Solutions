def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    t = recommended[:k]

    hits = 0

    for i in t:
        if i in relevant:
            hits = hits + 1

    p = hits / k if k > 0 else 0.0
    r = hits / len(relevant) if len(relevant) > 0 else 0.0

    return [p, r]