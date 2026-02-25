def risk_engine(score: float):
    if score < 0.3:
        return {
            "risk_score": round(score, 3),
            "risk_level": "LOW",
            "alert": "GREEN",
            "action": "Routine monitoring",
            "confidence": round(1-score, 3)
        }
    elif score < 0.6:
        return {
            "risk_score": round(score, 3),
            "risk_level": "MEDIUM",
            "alert": "YELLOW",
            "action": "Medical screening recommended",
            "confidence": round(1-score, 3)
        }
    else:
        return {
            "risk_score": round(score, 3),
            "risk_level": "HIGH",
            "alert": "RED",
            "action": "Immediate hospital referral",
            "confidence": round(1-score, 3)
        }
