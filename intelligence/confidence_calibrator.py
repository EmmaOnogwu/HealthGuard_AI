# intelligence/confidence_calibrator.py

def calibrate_confidence(model_output, patient_data):
    base_confidence = model_output.get("confidence", 0.7)

    data_quality = 1.0

    # Penalize missing data
    if len(patient_data.keys()) < 5:
        data_quality -= 0.2

    # Penalize low signal features
    if patient_data.get("smoking_years", 0) == 0 and patient_data.get("family_history", False) is False:
        data_quality -= 0.1

    final_confidence = base_confidence * data_quality
    return round(min(max(final_confidence, 0.1), 0.99), 3)
