# clinical_reasoning/diagnostic_engine.py

# clinical_reasoning/diagnostic_engine.py

# Use direct import for testing
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from disease_profiles import disease_profiles





def calculate_disease_score(patient_data, disease):
    score = 0.0
    weights = disease["weights"]

    for feature, weight in weights.items():
        if feature in patient_data and patient_data[feature]:
            score += weight

    return score


def diagnostic_reasoning(patient_data):
    results = []
    total_score = 0.0

    for key, disease in disease_profiles.items():
        score = calculate_disease_score(patient_data, disease)

        results.append({
            "disease": disease["name"],
            "raw_score": score
        })

        total_score += score

    # Normalize to probabilities
    for r in results:
        if total_score > 0:
            r["probability"] = round(r["raw_score"] / total_score, 3)
        else:
            r["probability"] = 0.0

    # Sort descending
    results = sorted(results, key=lambda x: x["probability"], reverse=True)

    return {
        "differential": results,
        "primary_suspect": results[0]["disease"] if results else None,
        "confidence": round(results[0]["probability"], 2) if results else 0
    }
