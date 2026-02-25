# clinical_reasoning/disease_profiles.py

disease_profiles = {

    "lung_cancer": {
        "name": "Lung Cancer",
        "symptoms": ["chronic_cough", "weight_loss", "shortness_of_breath"],
        "risk_factors": ["smoking_years", "age", "occupational_exposure", "family_history"],
        "weights": {
            "chronic_cough": 0.15,
            "weight_loss": 0.15,
            "smoking_years": 0.25,
            "age": 0.20,
            "occupational_exposure": 0.15,
            "family_history": 0.10
        }
    },

    "breast_cancer": {
        "name": "Breast Cancer",
        "symptoms": ["breast_lump", "breast_pain", "nipple_discharge", "skin_changes"],
        "risk_factors": ["age", "family_history", "genetic_risk"],
        "weights": {
            "breast_lump": 0.30,
            "nipple_discharge": 0.20,
            "skin_changes": 0.15,
            "age": 0.15,
            "family_history": 0.10,
            "genetic_risk": 0.10
        }
    },

    "copd": {
        "name": "COPD",
        "symptoms": ["chronic_cough", "shortness_of_breath"],
        "risk_factors": ["smoking_years", "age"],
        "weights": {
            "chronic_cough": 0.25,
            "shortness_of_breath": 0.30,
            "smoking_years": 0.30,
            "age": 0.15
        }
    },

    "cardiac_arrest": {
        "name": "Cardiac Arrest",
        "symptoms": ["chest_pain", "collapse", "loss_of_consciousness", "no_pulse"],
        "risk_factors": ["heart_disease", "hypertension", "diabetes"],
        "weights": {
            "chest_pain": 0.30,
            "collapse": 0.25,
            "loss_of_consciousness": 0.25,
            "heart_disease": 0.10,
            "hypertension": 0.05,
            "diabetes": 0.05
        }
    }

}
