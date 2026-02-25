from fastapi import APIRouter
from app.schemas.patient_schema import LungInput
from app.services.prediction_service import predict_lung_risk
from app.confidence_engine import ConfidenceEngine
from app.explainability_engine import ExplainabilityEngine

router = APIRouter()

conf_engine = ConfidenceEngine()
explain_engine = ExplainabilityEngine()

@router.post("/predict/lung")
def predict_lung(data: LungInput):
    input_data = data.dict()
    result = predict_lung_risk(input_data)

    # Confidence Engine (safe integration)
    try:
        confidence = conf_engine.compute_confidence(
            input_data=input_data,
            risk_score=result.get("risk_score", 0.0),
            features=list(input_data.keys())
        )
    except Exception as e:
        confidence = 0.0
        result["confidence_error"] = str(e)

    # Explainability Engine
    try:
        explanations = explain_engine.compute_explanation(input_data)
    except Exception as e:
        explanations = {"error": str(e)}

    result["confidence"] = confidence
    result["explanations"] = explanations

    return result
