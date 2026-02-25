# cdi_engine/clinical_engine.py

class ClinicalRulesEngine:
    def __init__(self):
        self.rules = [
            self.smoking_age_rule,
            self.symptom_cluster_rule,
            self.oxygen_rule,
            self.family_history_rule,
            self.weight_loss_rule
        ]

    def evaluate(self, patient_data: dict) -> dict:
        """
        Applies clinical rules to patient data.
        Returns medical flags and risk modifiers.
        """
        flags = []
        risk_boost = 0.0

        for rule in self.rules:
            result = rule(patient_data)
            if result:
                flags.append(result["flag"])
                risk_boost += result["risk_boost"]

        return {
            "clinical_flags": flags,
            "risk_boost": min(risk_boost, 0.4)  # safety cap
        }

    # ------------------ RULES ------------------

    def smoking_age_rule(self, data):
        if data.get("smoking_years", 0) > 10 and data.get("age", 0) > 50:
            return {
                "flag": "High-risk smoker profile",
                "risk_boost": 0.15
            }

    def symptom_cluster_rule(self, data):
        symptoms = [
            data.get("chronic_cough"),
            data.get("chest_pain"),
            data.get("shortness_of_breath")
        ]
        if sum(bool(s) for s in symptoms) >= 2:
            return {
                "flag": "Respiratory symptom cluster",
                "risk_boost": 0.18
            }

    def oxygen_rule(self, data):
        if data.get("oxygen_saturation", 100) < 92:
            return {
                "flag": "Low oxygen saturation",
                "risk_boost": 0.25
            }

    def family_history_rule(self, data):
        if data.get("family_history_cancer") is True:
            return {
                "flag": "Genetic risk factor present",
                "risk_boost": 0.12
            }

    def weight_loss_rule(self, data):
        if data.get("unexplained_weight_loss") is True:
            return {
                "flag": "Unexplained weight loss",
                "risk_boost": 0.14
            }

