from ai_engine.risk_scoring import compute_risk_score, compute_clinical_score, compute_demographic_score
from ai_engine.risk_classifier import classify_risk
from ai_engine.alert_system import map_alert
from ai_engine.decision_engine import decide_action
from ai_engine.confidence_engine import compute_confidence
from ai_engine.explainability_engine import generate_explanations

data = {
    "age": 65,
    "gender": "male",
    "smoking_years": 25,
    "chronic_cough": 1,
    "chest_pain": 0,
    "weight_loss": 1,
    "shortness_of_breath": 1,
    "hemoptysis": 0,
    "family_history": 1,
    "occupational_exposure": 1,
    "urban_exposure": 1
}

model_probability = 0.72

clinical_score = compute_clinical_score(data)
demographic_score = compute_demographic_score(data)

risk = compute_risk_score(model_probability, data)
level = classify_risk(risk)
alert = map_alert(level)
decision = decide_action(alert)

confidence = compute_confidence(
    model_probability,
    data,
    clinical_score,
    demographic_score
)

explanations = generate_explanations(data)

print("\n--- AI MEDICAL REPORT ---")
print("RISK SCORE:", risk)
print("RISK LEVEL:", level)
print("ALERT:", alert)
print("DECISION:", decision)
print("CONFIDENCE:", confidence)
print("\nEXPLANATIONS:", explanations)



