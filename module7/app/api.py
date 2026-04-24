from fastapi import APIRouter, HTTPException

from module7.app.decision import build_final_decision
from module7.app.schema import ContextSchema, ProbabilitiesRequest
from module7.app.service import calculate_bias_score, context_service

router = APIRouter(prefix="/context", tags=["context"])

print("✅ MODULE 7 API LOADED")


@router.post("")
def set_context(context: dict):
    try:
        validated = ContextSchema.validate(context)
        context_service.set_context(validated)
        return {"message": "Context set successfully", "context": validated}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/apply-context")
def apply_context(payload: dict):
    """
    Apply stored context to input probabilities.

    Input:
        {
            "probabilities": [0.7, 0.4]
        }

    Output:
        {
            "original_probabilities": [...],
            "adjusted_probabilities": [...],
            "context_weights": {...}
        }
    """
    try:
        # -------- VALIDATION --------
        if "probabilities" not in payload:
            raise ValueError("Missing 'probabilities' field")

        probabilities = payload["probabilities"]

        if not isinstance(probabilities, list):
            raise ValueError("probabilities must be a list")

        if len(probabilities) == 0:
            raise ValueError("probabilities cannot be empty")

        for p in probabilities:
            if not isinstance(p, (int, float)):
                raise ValueError("All probabilities must be numeric")

        # -------- APPLY CONTEXT --------
        result = context_service.apply_context_to_predictions(probabilities)

        return result

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


def _build_context_explanation(context: dict, context_weights: dict) -> str:
    if not context:
        return "No context applied"

    directional_factors = {
        key: value
        for key, value in context_weights.items()
        if key in {"region", "resource_level"} and value != 0
    }
    if not directional_factors:
        return "Context provided, but no matching factors affected confidence"

    increased = [name for name, weight in directional_factors.items() if weight > 0]
    decreased = [name for name, weight in directional_factors.items() if weight < 0]

    if increased and decreased:
        return (
            "Confidence increased due to "
            + ", ".join(increased)
            + " and decreased due to "
            + ", ".join(decreased)
        )
    if increased:
        return "Confidence adjusted upward due to " + ", ".join(increased)
    return "Confidence adjusted downward due to " + ", ".join(decreased)


@router.post("/explain")
def explain_context(payload: ProbabilitiesRequest):
    probabilities = payload.probabilities
    context = context_service.get_context()

    result = context_service.apply_context_to_predictions(probabilities)
    weights = result["context_weights"]

    return {
        "input_probabilities": probabilities,
        "adjusted_probabilities": result["adjusted_probabilities"],
        "applied_context": {
            "region": str(context.get("region", "")),
            "resource_level": str(context.get("resource_level", "")),
        },
        "context_weights": {
            "region": float(weights.get("region", 0.0)),
            "resource_level": float(weights.get("resource_level", 0.0)),
        },
        "explanation": _build_context_explanation(context, weights),
    }


@router.post("/bias-score")
def context_bias_score(payload: ProbabilitiesRequest):
    return calculate_bias_score(payload.probabilities)


@router.post("/final")
def final_decision(payload: ProbabilitiesRequest):
    return build_final_decision(payload.probabilities)


def _build_decision_explanation(result: dict) -> str:
    if result.get("final_decision", -1) == -1:
        return "No decision could be made due to empty input"

    final_decision = result.get("final_decision", -1)
    confidence = float(result.get("confidence", 0.0))
    bias_score = float(result.get("bias_score", 0.0))

    if confidence < 0.5:
        confidence_text = "low confidence"
    elif confidence <= 0.75:
        confidence_text = "moderate confidence"
    else:
        confidence_text = "high confidence"

    if bias_score == 0:
        impact_text = "had no impact on the decision"
    elif bias_score < 0.2:
        impact_text = "slightly influenced the decision"
    else:
        impact_text = "significantly influenced the decision"

    return (
        f"The model selected class {final_decision} with {confidence_text} "
        f"(confidence {confidence:.2f}). Context {impact_text}."
    )


@router.post("/explain-final")
def explain_final_decision(payload: ProbabilitiesRequest):
    result = build_final_decision(payload.probabilities)

    return {
        "final_decision": result["final_decision"],
        "confidence": result["confidence"],
        "bias_score": result["bias_score"],
        "explanation": _build_decision_explanation(result),
        "adjusted_probabilities": result["adjusted_probabilities"],
    }
