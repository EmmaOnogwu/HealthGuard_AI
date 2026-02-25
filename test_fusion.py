from clinical_fusion.fusion_engine import clinical_fusion

# Simulated patient data
patient_data = {
    "age": 62,
    "smoking_years": 25,
    "chronic_cough": True,
    "weight_loss": True,
    "shortness_of_breath": True
}

# Simulated outputs
risk_output = {
    "risk_score": 0.85,
    "risk_level": "HIGH"
}

diagnostic_output = {
    "primary_diagnosis": "Lung Cancer",
    "confidence": 0.92,
    "differential": [
        {"condition": "Lung Cancer", "probability": 0.92},
        {"condition": "COPD", "probability": 0.55}
    ]
}

result = clinical_fusion(patient_data, risk_output, diagnostic_output)

print("\n--- CLINICAL FUSION OUTPUT ---")
for k, v in result.items():
    print(f"{k}: {v}")
