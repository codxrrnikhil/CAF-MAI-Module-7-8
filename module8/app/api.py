from fastapi import APIRouter

from module7.app.schema import ProbabilitiesRequest
from module8.app.decision import build_final_decision

router = APIRouter(prefix="/decision", tags=["decision"])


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


@router.post("/final")
def final_decision(payload: ProbabilitiesRequest):
    return build_final_decision(payload.probabilities)


@router.post("/explain-final")
def explain_final_decision(payload: ProbabilitiesRequest):
    result = build_final_decision(payload.probabilities)
    return {
        "final_decision": result["final_decision"],
        "confidence": result["confidence"],
        "bias_score": result["bias_score"],
        "adjusted_probabilities": result["adjusted_probabilities"],
        "explanation": _build_decision_explanation(result),
    }
