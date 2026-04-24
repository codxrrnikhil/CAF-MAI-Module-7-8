from pydantic import BaseModel


class ContextRequest(BaseModel):
    pass


class ContextResponse(BaseModel):
    pass


class ProbabilitiesRequest(BaseModel):
    probabilities: list[float]


class ContextSchema:
    FIXED_FIELDS = ["region", "hospital_type", "resource_level", "time_of_day"]

    @staticmethod
    def validate(context: dict) -> dict:
        if not isinstance(context, dict):
            raise ValueError("Context must be a dictionary")

        validated = {}

        for field in ContextSchema.FIXED_FIELDS:
            if field in context:
                value = context[field]
                if not isinstance(value, (str, int, float)):
                    raise ValueError(f"{field} must be string/int/float")
                validated[field] = value

        if "custom" in context:
            if not isinstance(context["custom"], dict):
                raise ValueError("custom must be a dictionary")
            validated["custom"] = context["custom"]

        return validated
