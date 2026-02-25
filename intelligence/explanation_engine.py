# intelligence/explanation_engine.py

def generate_explanations(patient_data, model_output):
    explanations = []

    if patient_data.get("smoking_years", 0) > 10:
        explanations.append("Long-term smoking history significantly increases pulmonary malignancy risk")

    if patient_data.get("age", 0) > 50:
        explanations.append("Advanced age is a major independent lung disease risk factor")

    if patient_data.get("family_history", False):
        explanations.append("Positive family history increases genetic susceptibility")

    if model_output["risk_score"] > 0.7:
        explanations.append("Model ensemble consensus indicates high-risk pattern recognition")

    if not explanations:
        explanations.append("No dominant clinical risk factors detected")

    return explanations
