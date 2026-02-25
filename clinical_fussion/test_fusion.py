import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from clinical_fussion.fusion_engine import clinical_fusion

# ---------------------------
# Sample patient input
# ---------------------------
patient_data = {
    "age": 62,
    "smoking_years": 25,
    "family_history": True
}

risk_output = {
    "risk_score": 0.91,
    "risk_level": "HIGH"
}

diagnostic_output = {
    "confidence": 0.78,
    "primary_diagnosis": "Suspected Lung Cancer"
}

# ---------------------------
# Run Fusion + Intelligence
# ---------------------------
result = clinical_fusion(patient_data, risk_output, diagnostic_output)

# ---------------------------
# Print Output
# ---------------------------
print("\n===== FUSION + INTELLIGENCE OUTPUT =====\n")
print(result)
