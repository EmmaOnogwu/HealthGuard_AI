import numpy as np
from app.models.lung_model import lung_model
from app.utils.scoring import risk_engine

def predict_lung_risk(data: dict):
    features = np.array([[
        data["age"],
        data["gender"],
        data["smoking_years"],
        data["shortness_of_breath"],
        data["chest_pain"],
        data["fatigue"],
        data["pollution_exposure"],
        data["family_history"]
    ]])

    prediction = lung_model.predict_proba(features)[0][1]

    result = risk_engine(prediction)

    return result
