import numpy as np

class ConfidenceEngine:
    def __init__(self):
        pass

    def data_completeness(self, input_data: dict):
        total = len(input_data)
        filled = sum([1 for v in input_data.values() if v is not None])
        return filled / total if total > 0 else 0.0

    def model_certainty(self, risk_score: float):
        # Distance from decision boundary (0.5)
        return 1 - abs(0.5 - risk_score) * 2

    def feature_stability(self, features: dict):
        # Placeholder for later statistical stability model
        return 0.85

    def input_validity(self, input_data: dict):
        valid = 0
        total = len(input_data)
        for k, v in input_data.items():
            if v is None:
                continue
            if isinstance(v, (int, float)):
                valid += 1
        return valid / total if total > 0 else 0.0

    def compute_confidence(self, input_data: dict, risk_score: float, features: dict):
        scores = [
            self.data_completeness(input_data),
            self.model_certainty(risk_score),
            self.feature_stability(features),
            self.input_validity(input_data)
        ]
        return round(float(np.mean(scores)), 3)
