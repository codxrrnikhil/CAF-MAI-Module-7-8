from module7.app.schema import ContextRequest, ContextResponse
from module7.app.encoder import encode_context
from module7.app.injector import apply_context


def _classify_bias_impact(bias_score: float) -> str:
    if bias_score <= 0.05:
        return "negligible"
    if bias_score <= 0.15:
        return "low"
    if bias_score <= 0.30:
        return "moderate"
    return "high"


def _bias_details(impact: str) -> str:
    if impact == "none":
        return "No context was set, so predictions were unchanged"
    if impact == "negligible":
        return "Context had minimal impact on prediction"
    if impact == "low":
        return "Context slightly altered prediction confidence"
    if impact == "moderate":
        return "Context moderately altered prediction confidence"
    return "Context significantly altered prediction confidence"


def build_context(request: ContextRequest) -> ContextResponse:
    raise NotImplementedError("Context service is not implemented yet.")


class ContextService:
    def __init__(self):
        self._context = {}

    def set_context(self, context: dict):
        self._context = context

    def get_context(self) -> dict:
        return self._context

    def apply_context_to_predictions(self, probabilities: list):
        context = self.get_context()
        weights = encode_context(context)
        adjusted_probs = apply_context(probabilities, weights)

        return {
            "original_probabilities": probabilities,
            "adjusted_probabilities": adjusted_probs,
            "context_weights": weights,
        }


context_service = ContextService()


def calculate_bias_score(probabilities: list[float]) -> dict:
    context = context_service.get_context()

    if not probabilities:
        return {
            "original_probabilities": [],
            "adjusted_probabilities": [],
            "bias_score": 0.0,
            "impact": "none" if not context else "negligible",
            "details": (
                "No input probabilities provided"
                if context
                else "No context was set, so predictions were unchanged"
            ),
        }

    if not context:
        return {
            "original_probabilities": probabilities,
            "adjusted_probabilities": probabilities,
            "bias_score": 0.0,
            "impact": "none",
            "details": _bias_details("none"),
        }

    result = context_service.apply_context_to_predictions(probabilities)
    adjusted_probabilities = result["adjusted_probabilities"]
    absolute_differences = [
        abs(original - adjusted)
        for original, adjusted in zip(probabilities, adjusted_probabilities)
    ]
    bias_score = sum(absolute_differences) / len(absolute_differences)
    impact = _classify_bias_impact(bias_score)

    return {
        "original_probabilities": probabilities,
        "adjusted_probabilities": adjusted_probabilities,
        "bias_score": bias_score,
        "impact": impact,
        "details": _bias_details(impact),
    }
