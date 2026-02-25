# api/app.py
from fastapi import FastAPI
from api.schema import PatientData

from ai_engine.risk_scoring import compute_risk_score, compute_clinical_score, compute_demographic_score
from ai_engine.risk_classifier import classify_risk
from ai_engine.alert_system import map_alert
from ai_engine.decision_engine import decide_action
from ai_engine.confidence_engine import compute_confidence
from ai_engine.explainability_engine import generate_explanations

app = FastAPI(
    title="HealthGuard AI",
    description="Clinical AI Risk Assessment Platform",
    version="1.0.0"
)

@app.get("/health")
def health_check():
    return {"status": "OK", "service": "HealthGuard_AI"}

@app.get("/status")
def system_status():
    return {
        "engine": "ACTIVE",
        "modules": [
            "risk_scoring",
            "risk_classifier",
            "alert_system",
            "decision_engine",
            "confidence_engine",
            "explainability_engine",
            "api_layer"
        ],
        "deployment": "READY"
    }

@app.post("/predict")
def predict(data: PatientData):

    patient_data = data.dict()

    model_probability = 0.72  # (temporary static value; will connect real ML model later)

    clinical_score = compute_clinical_score(patient_data)
    demographic_score = compute_demographic_score(patient_data)

    risk_score = compute_risk_score(model_probability, patient_data)
    risk_level = classify_risk(risk_score)

    alert = map_alert(risk_level)
    decision = decide_action(alert)

    confidence = compute_confidence(
        model_probability,
        patient_data,
        clinical_score,
        demographic_score
    )

    explanations = generate_explanations(patient_data)

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "alert": alert["alert"],
        "action": decision["action"],
        "confidence": confidence,
        "explanations": explanations,
        "full_alert": alert,
        "decision_engine": decision
    }
