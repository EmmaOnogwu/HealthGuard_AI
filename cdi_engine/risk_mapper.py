# cdi_engine/risk_mapper.py

class RiskMapper:
    def __init__(self):
        self.risk_levels = [
            self.low_risk,
            self.moderate_risk,
            self.high_risk,
            self.critical_risk
        ]

    def map_risk(self, risk_score: float) -> dict:
        """
        Maps numeric risk score to clinical risk classification.
        """
        for level in self.risk_levels:
            result = level(risk_score)
            if result:
                return result

        # fallback safety
        return {
            "risk_level": "UNKNOWN",
            "color": "GRAY",
            "triage": "REVIEW",
            "urgency": "UNDETERMINED",
            "care_level": "MANUAL_REVIEW"
        }

    # ------------------ RISK LEVELS ------------------

    def low_risk(self, score):
        if 0.0 <= score <= 0.30:
            return {
                "risk_level": "LOW",
                "color": "GREEN",
                "triage": "ROUTINE",
                "urgency": "LOW",
                "care_level": "Self-care / Monitoring"
            }

    def moderate_risk(self, score):
        if 0.31 <= score <= 0.60:
            return {
                "risk_level": "MODERATE",
                "color": "YELLOW",
                "triage": "PRIORITY",
                "urgency": "MEDIUM",
                "care_level": "Primary care referral"
            }

    def high_risk(self, score):
        if 0.61 <= score <= 0.80:
            return {
                "risk_level": "HIGH",
                "color": "ORANGE",
                "triage": "URGENT",
                "urgency": "HIGH",
                "care_level": "Specialist referral"
            }

    def critical_risk(self, score):
        if 0.81 <= score <= 1.0:
            return {
                "risk_level": "CRITICAL",
                "color": "RED",
                "triage": "EMERGENCY",
                "urgency": "IMMEDIATE",
                "care_level": "Emergency hospital care"
            }
