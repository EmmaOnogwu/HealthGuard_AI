# intelligence/clinical_reasoner.py

from intelligence.differential_engine import generate_differentials
from intelligence.explanation_engine import generate_explanations
from intelligence.confidence_calibrator import calibrate_confidence

def clinical_reasoning_engine(patient_data, model_output):
    """
    Transforms raw AI outputs into clinical intelligence
    """

    # Differential diagnosis reasoning
    differentials = generate_differentials(patient_data, model_output)

    # Explainability
    explanations = generate_explanations(patient_data, model_output)

    # Confidence calibration
    confidence = calibrate_confidence(model_output, patient_data)

    return {
        "risk_score": model_output["risk_score"],
        "risk_level": model_output["risk_level"],
        "alert": model_output["alert"],
        "action": model_output["action"],
        "confidence": confidence,
        "differential_diagnosis": differentials,
        "clinical_explanations": explanations
    }
