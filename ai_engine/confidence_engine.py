# ai_engine/confidence_engine.py

def compute_data_quality(data, expected_fields):
    present = 0
    for field in expected_fields:
        if field in data and data[field] is not None:
            present += 1
    return present / len(expected_fields)


def compute_signal_strength(data):
    high_risk_signals = [
        "hemoptysis",
        "chronic_cough",
        "weight_loss",
        "shortness_of_breath",
        "chest_pain",
        "smoking_years",
        "family_history",
        "occupational_exposure"
    ]

    count = 0
    for s in high_risk_signals:
        if s == "smoking_years":
            if data.get("smoking_years", 0) > 15:
                count += 1
        else:
            if data.get(s, 0) == 1:
                count += 1

    return min(count / len(high_risk_signals), 1.0)


def compute_consistency(model_prob, clinical_score, demographic_score):
    avg = (model_prob + clinical_score + demographic_score) / 3
    variance = (
        abs(model_prob - avg) +
        abs(clinical_score - avg) +
        abs(demographic_score - avg)
    ) / 3

    consistency = 1 - variance
    return max(min(consistency, 1.0), 0.0)


def compute_confidence(model_probability, data, clinical_score, demographic_score):
    expected_fields = [
        "age", "gender", "smoking_years", "chronic_cough",
        "chest_pain", "weight_loss", "shortness_of_breath",
        "hemoptysis", "family_history", "occupational_exposure",
        "urban_exposure"
    ]

    model_confidence = model_probability
    data_quality = compute_data_quality(data, expected_fields)
    signal_strength = compute_signal_strength(data)
    consistency = compute_consistency(model_probability, clinical_score, demographic_score)

    confidence = (
        model_confidence * 0.4 +
        data_quality * 0.2 +
        signal_strength * 0.2 +
        consistency * 0.2
    )

    return round(min(max(confidence, 0.0), 1.0), 3)
