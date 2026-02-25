# intelligence/differential_engine.py

def generate_differentials(patient_data, model_output):
    risk = model_output["risk_score"]

    differentials = []

    if risk >= 0.85:
        differentials.extend([
            {"condition": "Lung Cancer", "probability": 0.55},
            {"condition": "Pulmonary Fibrosis", "probability": 0.20},
            {"condition": "COPD", "probability": 0.15},
            {"condition": "Tuberculosis", "probability": 0.10},
        ])
    elif risk >= 0.6:
        differentials.extend([
            {"condition": "Early Lung Malignancy", "probability": 0.35},
            {"condition": "Chronic Bronchitis", "probability": 0.30},
            {"condition": "Asthma", "probability": 0.20},
            {"condition": "Pulmonary Infection", "probability": 0.15},
        ])
    else:
        differentials.extend([
            {"condition": "Low respiratory pathology risk", "probability": 0.70},
            {"condition": "Transient respiratory symptoms", "probability": 0.30},
        ])

    return differentials
