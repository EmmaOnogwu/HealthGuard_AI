class ExplainabilityEngine:
    def __init__(self):
        # Define feature importance weights (domain knowledge based)
        self.feature_weights = {
            "smoking_years": 0.30,
            "chest_pain": 0.20,
            "shortness_of_breath": 0.20,
            "family_history": 0.15,
            "age": 0.10,
            "fatigue": 0.03,
            "pollution_exposure": 0.02
        }

    def compute_explanation(self, input_data: dict):
        contributions = []

        for feature, weight in self.feature_weights.items():
            value = input_data.get(feature, 0)
            impact_score = value * weight
            contributions.append({
                "feature": feature,
                "impact_score": round(impact_score, 3)
            })

        # Sort by impact
        contributions = sorted(contributions, key=lambda x: x["impact_score"], reverse=True)

        # Map to human-readable impact
        explained = []
        for item in contributions:
            score = item["impact_score"]
            if score > 0.25:
                level = "very_high"
            elif score > 0.15:
                level = "high"
            elif score > 0.07:
                level = "medium"
            else:
                level = "low"

            explained.append({
                "feature": item["feature"],
                "impact": level
            })

        top_factors = explained[:5]

        summary = self.generate_summary(top_factors)

        return {
            "top_risk_factors": top_factors,
            "summary": summary
        }

    def generate_summary(self, factors):
        names = [f["feature"].replace("_", " ") for f in factors]

        return (
            "High lung cancer risk driven primarily by " +
            ", ".join(names[:3]) +
            ", with contributing factors from " +
            ", ".join(names[3:]) +
            "."
        )
