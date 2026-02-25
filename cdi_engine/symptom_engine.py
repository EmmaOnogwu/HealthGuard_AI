# cdi_engine/symptom_engine.py

class SymptomIntelligenceEngine:
    def __init__(self):
        self.patterns = [
            self.respiratory_distress_pattern,
            self.malignancy_signature_pattern,
            self.chronic_disease_pattern,
            self.emergency_pattern,
            self.infection_pattern
        ]

    def analyze(self, patient_data: dict) -> dict:
        """
        Analyzes symptom patterns.
        Returns detected patterns and severity modifiers.
        """
        detected_patterns = []
        severity_boost = 0.0

        for pattern in self.patterns:
            result = pattern(patient_data)
            if result:
                detected_patterns.append(result["pattern"])
                severity_boost += result["severity_boost"]

        return {
            "symptom_patterns": detected_patterns,
            "severity_boost": min(severity_boost, 0.5)  # safety cap
        }

    # ------------------ PATTERN DETECTORS ------------------

    def respiratory_distress_pattern(self, data):
        conditions = [
            data.get("shortness_of_breath"),
            data.get("oxygen_saturation", 100) < 92,
            data.get("chest_pain"),
            data.get("rapid_breathing")
        ]
        if sum(bool(c) for c in conditions) >= 2:
            return {
                "pattern": "Respiratory distress pattern",
                "severity_boost": 0.25
            }

    def malignancy_signature_pattern(self, data):
        conditions = [
            data.get("chronic_cough"),
            data.get("unexplained_weight_loss"),
            data.get("fatigue"),
            data.get("night_sweats"),
            data.get("smoking_years", 0) > 10
        ]
        if sum(bool(c) for c in conditions) >= 3:
            return {
                "pattern": "Possible malignancy signature",
                "severity_boost": 0.3
            }

    def chronic_disease_pattern(self, data):
        conditions = [
            data.get("long_term_smoker"),
            data.get("persistent_symptoms"),
            data.get("recurrent_infections")
        ]
        if sum(bool(c) for c in conditions) >= 2:
            return {
                "pattern": "Chronic disease progression pattern",
                "severity_boost": 0.2
            }

    def emergency_pattern(self, data):
        conditions = [
            data.get("oxygen_saturation", 100) < 88,
            data.get("loss_of_consciousness"),
            data.get("severe_chest_pain"),
            data.get("cyanosis")
        ]
        if any(conditions):
            return {
                "pattern": "Medical emergency pattern",
                "severity_boost": 0.4
            }

    def infection_pattern(self, data):
        conditions = [
            data.get("fever"),
            data.get("productive_cough"),
            data.get("chills"),
            data.get("body_aches")
        ]
        if sum(bool(c) for c in conditions) >= 2:
            return {
                "pattern": "Infectious disease pattern",
                "severity_boost": 0.18
            }
