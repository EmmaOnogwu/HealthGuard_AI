from clinical_reasoning.diagnostic_engine import diagnostic_reasoning

# Simulated patient
patient_data = {
    "age": 62,
    "smoking_years": 30,
    "chronic_cough": True,
    "weight_loss": True,
    "shortness_of_breath": True,
    "occupational_exposure": True,
    "family_history": True,

    # breast cancer fields
    "breast_lump": False,
    "nipple_discharge": False,

    # cardiac fields
    "chest_pain": False,
    "collapse": False
}

result = diagnostic_reasoning(patient_data)

print("\n--- DIAGNOSTIC REASONING OUTPUT ---")
for d in result["differential"]:
    print(f"{d['condition']}: {d['probability']}")


print("\nPRIMARY DIAGNOSIS:", result["primary_diagnosis"])

print("CONFIDENCE:", result["confidence"])
