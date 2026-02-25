# ai_engine/alert_system.py

def map_alert(risk_level):
    if risk_level == "LOW":
        return {
            "alert": "GREEN",
            "urgency": "LOW",
            "priority": 4,
            "message": "No immediate action required. Continue routine monitoring."
        }

    elif risk_level == "MEDIUM":
        return {
            "alert": "AMBER",
            "urgency": "MODERATE",
            "priority": 3,
            "message": "Schedule medical screening and lifestyle intervention."
        }

    elif risk_level == "HIGH":
        return {
            "alert": "RED",
            "urgency": "HIGH",
            "priority": 2,
            "message": "Urgent medical evaluation required. Refer to hospital."
        }

    elif risk_level == "CRITICAL":
        return {
            "alert": "BLACK",
            "urgency": "EMERGENCY",
            "priority": 1,
            "message": "Medical emergency. Immediate hospital admission required."
        }

    else:
        return {
            "alert": "UNKNOWN",
            "urgency": "UNKNOWN",
            "priority": 5,
            "message": "Unable to classify risk level."
        }
