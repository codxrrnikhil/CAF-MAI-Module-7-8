from module7.app.service import calculate_bias_score, context_service


def build_final_decision(probabilities: list[float]) -> dict:
    if not probabilities:
        return {
            "original_probabilities": [],
            "adjusted_probabilities": [],
            "final_decision": -1,
            "confidence": 0.0,
            "bias_score": 0.0,
            "context_weights": {},
        }

    apply_result = context_service.apply_context_to_predictions(probabilities)
    adjusted_probabilities = apply_result["adjusted_probabilities"]

    max_confidence = max(adjusted_probabilities) if adjusted_probabilities else 0.0
    final_decision = (
        adjusted_probabilities.index(max_confidence) if adjusted_probabilities else -1
    )

    bias_result = calculate_bias_score(probabilities)

    return {
        "original_probabilities": apply_result["original_probabilities"],
        "adjusted_probabilities": adjusted_probabilities,
        "final_decision": final_decision,
        "confidence": max_confidence,
        "bias_score": float(bias_result["bias_score"]),
        "context_weights": apply_result["context_weights"],
    }
