# ai_engine/risk_scoring.py

def compute_clinical_score(data):
    score = 0.0
    
    if data.get("smoking_years", 0) > 20:
        score += 0.25
    if data.get("chronic_cough", 0) == 1:
        score += 0.15
    if data.get("chest_pain", 0) == 1:
        score += 0.15
    if data.get("weight_loss", 0) == 1:
        score += 0.10
    if data.get("shortness_of_breath", 0) == 1:
        score += 0.10
    if data.get("hemoptysis", 0) == 1:
        score += 0.30
    if data.get("family_history", 0) == 1:
        score += 0.10
    if data.get("occupational_exposure", 0) == 1:
        score += 0.15

    return min(score, 1.0)


def compute_demographic_score(data):
    score = 0.0
    age = data.get("age", 0)

    if age >= 60:
        score += 0.20
    elif age >= 45:
        score += 0.10

    if data.get("gender", "").lower() == "male":
        score += 0.05

    if data.get("urban_exposure", 0) == 1:
        score += 0.05

    return min(score, 1.0)


def compute_risk_score(model_probability, data):
    model_weight = 0.5
    clinical_weight = 0.3
    demographic_weight = 0.2

    clinical_score = compute_clinical_score(data)
    demographic_score = compute_demographic_score(data)

    risk_score = (
        (model_probability * model_weight) +
        (clinical_score * clinical_weight) +
        (demographic_score * demographic_weight)
    )

    return round(min(risk_score, 1.0), 3)
