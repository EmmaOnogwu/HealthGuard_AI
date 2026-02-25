# ai_engine/decision_engine.py

def decide_action(alert_data):
    alert = alert_data.get("alert")

    if alert == "GREEN":
        return {
            "action": "monitor",
            "workflow": "routine_followup",
            "notify": False,
            "escalation": False,
            "description": "Routine monitoring and periodic health checkups."
        }

    elif alert == "AMBER":
        return {
            "action": "schedule_screening",
            "workflow": "clinical_screening",
            "notify": True,
            "escalation": False,
            "description": "Schedule medical screening and preventive intervention."
        }

    elif alert == "RED":
        return {
            "action": "hospital_referral",
            "workflow": "urgent_referral",
            "notify": True,
            "escalation": True,
            "description": "Immediate hospital referral and urgent medical evaluation."
        }

    elif alert == "BLACK":
        return {
            "action": "emergency_protocol",
            "workflow": "emergency_response",
            "notify": True,
            "escalation": True,
            "description": "Activate emergency protocol and immediate hospital admission."
        }

    else:
        return {
            "action": "unknown",
            "workflow": "manual_review",
            "notify": True,
            "escalation": True,
            "description": "Manual medical review required."
        }
