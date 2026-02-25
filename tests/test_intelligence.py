import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from intelligence.clinical_reasoner import clinical_reasoning_engine

patient_data = {
    "age": 62,
    "smoking_years": 25,
    "family_history": True
}

model_output = {
    "risk_score": 0.91,
    "risk_level": "HIGH",
    "alert": "RED",
    "action": "Immediate hospital referral",
    "confidence": 0.78
}

result = clinical_reasoning_engine(patient_data, model_output)

print("\n===== CLINICAL INTELLIGENCE OUTPUT =====\n")
print(result)
