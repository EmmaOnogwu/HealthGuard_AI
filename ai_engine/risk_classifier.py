# ai_engine/risk_classifier.py

def classify_risk(risk_score):
    if risk_score < 0.30:
        return "LOW"
    elif risk_score < 0.60:
        return "MEDIUM"
    elif risk_score < 0.80:
        return "HIGH"
    else:
        return "CRITICAL"
