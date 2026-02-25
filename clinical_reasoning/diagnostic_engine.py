# clinical_reasoning/diagnostic_engine.py

import sys
import os

# Force clinical_reasoning directory into Python path
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

# Import disease profiles
import disease_profiles

disease_profiles = disease_profiles.disease_profiles


def calculate_disease_score(patient_data, disease):
    score = 0.0
    weights = disease.get("weights", {})

    for factor, weight in weights.items():
        value = patient_data.get(factor, 0)

        # Boolean symptoms
        if isinstance(value, bool):
            score += weight if value else 0

        # Numeric risk factors
        elif isinstance(value, (int, float)):
            score += weight * min(value / 10, 1)  # normalize

    return round(score, 3)


def diagnostic_reasoning(patient_data):
    results = {}

    for key, disease in disease_profiles.items():
        score = calculate_disease_score(patient_data, disease)
        results[disease["name"]] = score

    # Ranking
    ranked = sorted(results.items(), key=lambda x: x[1], reverse=True)
    primary = ranked[0]

    # Differential diagnosis
    differential = []
    for name, score in ranked:
        differential.append({
            "condition": name,
            "probability": round(score, 3)
        })

    return {
        "primary_diagnosis": primary[0],
        "confidence": round(primary[1], 3),
        "differential": differential,
        "all_scores": results
    }
