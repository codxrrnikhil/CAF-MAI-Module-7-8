def apply_context(probabilities, context_weights):
    """Adjust probabilities based on context"""

    adjusted = []

    total_adjustment = sum(context_weights.values()) if context_weights else 0

    for prob in probabilities:
        new_prob = prob + total_adjustment
        new_prob = max(0, min(1, new_prob))
        adjusted.append(new_prob)

    if not adjusted:
        return adjusted

    total = sum(adjusted)
    if total == 0:
        uniform_prob = 1 / len(adjusted)
        return [uniform_prob for _ in adjusted]

    return [p / total for p in adjusted]
