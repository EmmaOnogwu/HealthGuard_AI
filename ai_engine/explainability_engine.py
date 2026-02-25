# ai_engine/explainability_engine.py

def generate_explanations(data):
    explanations = []
    factors = []

    # Risk factor logic
    if data.get("smoking_years", 0) > 20:
        factors.append(("smoking_years", "Long-term smoking history", 0.25))

    if data.get("hemoptysis", 0) == 1:
        factors.append(("hemoptysis", "Coughing up blood", 0.30))

    if data.get("chronic_cough", 0) == 1:
        factors.append(("chronic_cough", "Persistent cough", 0.15))

    if data.get("weight_loss", 0) == 1:
        factors.append(("weight_loss", "Unexplained weight loss", 0.10))

    if data.get("shortness_of_breath", 0) == 1:
        factors.append(("shortness_of_breath", "Breathing difficulty", 0.10))

    if data.get("chest_pain", 0) == 1:
        factors.append(("chest_pain", "Chest pain", 0.15))

    if data.get("family_history", 0) == 1:
        factors.append(("family_history", "Family history of lung disease/cancer", 0.10))

    if data.get("occupational_exposure", 0) == 1:
        factors.append(("occupational_exposure", "Occupational exposure to harmful substances", 0.15))

    if data.get("age", 0) >= 60:
        factors.append(("age", "High-risk age group", 0.20))

    # Sort by weight
    factors_sorted = sorted(factors, key=lambda x: x[2], reverse=True)

    # Build explanations
    for f in factors_sorted:
        explanations.append({
            "feature": f[0],
            "reason": f[1],
            "impact_weight": f[2]
        })

    # Human readable summary
    human_summary = (
        "Risk assessment is elevated due to a combination of high-risk clinical symptoms, "
        "long-term exposure factors, and demographic risk indicators. The strongest contributors "
        "include smoking history, respiratory symptoms, and family/occupational risk factors."
    )

    # Doctor-facing explanation
    doctor_summary = (
        "The model indicates high clinical risk based on multi-factor analysis. "
        "Major contributing factors include prolonged smoking history, respiratory symptoms, "
        "systemic signs (e.g., weight loss), and exposure-related risks. "
        "Recommendation: urgent diagnostic evaluation and imaging."
    )

    # Patient-facing explanation
    patient_summary = (
        "Your risk assessment is high due to several health and lifestyle factors. "
        "These include long-term smoking, breathing problems, and other symptoms. "
        "We strongly recommend seeing a doctor as soon as possible for proper medical evaluation."
    )

    return {
        "top_risk_factors": explanations[:5],
        "all_factors": explanations,
        "human_summary": human_summary,
        "doctor_summary": doctor_summary,
        "patient_summary": patient_summary
    }
