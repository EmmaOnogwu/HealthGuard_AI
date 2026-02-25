# main.py
# HealthGuard_AI - Full Clinical Decision Intelligence Pipeline

from cdi_engine.decision_engine import CDIDecisionEngine
from cdi_engine.governance_engine import GovernanceEngine
from pprint import pprint

# ------------------ SAMPLE PATIENT DATA ------------------ #
patient_data = {
    "age": 58,
    "smoking_years": 25,
    "oxygen_saturation": 88,
    "unexplained_weight_loss": True,
    "chronic_cough": True,
    "family_history_cancer": True,
    "shortness_of_breath": True,
    "chest_pain": True,
    "fatigue": True,
    "night_sweats": False,
    "rapid_breathing": False,
    "long_term_smoker": True,
    "persistent_symptoms": True,
    "recurrent_infections": False,
    "loss_of_consciousness": False,
    "severe_chest_pain": False,
    "cyanosis": False,
    "fever": True,
    "productive_cough": True,
    "chills": True,
    "body_aches": True
}

# ------------------ ML BASE MODEL PREDICTION ------------------ #
model_prediction = 0.62  # Example risk score from ML model

# ------------------ RUN CDI ENGINE ------------------ #
cdi = CDIDecisionEngine()
cdi_result = cdi.run(
    patient_data=patient_data,
    base_model_risk=model_prediction
)

# ------------------ APPLY GOVERNANCE ENGINE ------------------ #
governor = GovernanceEngine()
final_output = governor.apply_governance(cdi_result)

# ------------------ PRINT FINAL OUTPUT ------------------ #
print("\n===== FINAL CDI + GOVERNANCE OUTPUT =====\n")
pprint(final_output)
