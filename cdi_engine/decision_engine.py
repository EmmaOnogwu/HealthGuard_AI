# cdi_engine/decision_engine.py

from cdi_engine.clinical_engine import ClinicalRulesEngine
from cdi_engine.symptom_engine import SymptomIntelligenceEngine
from cdi_engine.risk_mapper import RiskMapper


class CDIDecisionEngine:
    """
    Central Clinical Decision Intelligence Engine
    (Fusion brain of HealthGuard_AI)
    """

    def __init__(self):
        self.clinical_engine = ClinicalRulesEngine()
        self.symptom_engine = SymptomIntelligenceEngine()
        self.risk_mapper = RiskMapper()

    def run(self, patient_data: dict, base_model_risk: float) -> dict:
        """
        Executes full CDI pipeline
        """

        # ------------------ INPUT VALIDATION ------------------
        if not isinstance(patient_data, dict):
            raise ValueError("patient_data must be a dictionary")
        if not isinstance(base_model_risk, (float, int)):
            raise ValueError("base_model_risk must be numeric")

        # ------------------ LAYER 1: CLINICAL LOGIC ------------------
        clinical_result = self.clinical_engine.evaluate(patient_data)

        # ------------------ LAYER 2: SYMPTOM INTELLIGENCE ------------------
        symptom_result = self.symptom_engine.analyze(patient_data)

        # ------------------ LAYER 3: RISK FUSION ------------------
        final_risk = float(base_model_risk)
        final_risk += clinical_result.get("risk_boost", 0.0)
        final_risk += symptom_result.get("severity_boost", 0.0)
        final_risk = min(max(final_risk, 0.0), 1.0)  # clamp 0–1

        # ------------------ LAYER 4: RISK MAPPING ------------------
        risk_classification = self.risk_mapper.map_risk(final_risk)

        # ------------------ LAYER 5: DECISION INTELLIGENCE ------------------
        decision = self._decision_logic(
            risk_classification=risk_classification,
            clinical_flags=clinical_result.get("clinical_flags", []),
            symptom_patterns=symptom_result.get("symptom_patterns", [])
        )

        # ------------------ LAYER 6: PRIORITY & ESCALATION ------------------
        escalation = self._escalation_logic(
            risk_classification=risk_classification,
            decision=decision
        )

        # ------------------ FINAL CDI OUTPUT ------------------
        return {
            "base_model_risk": round(float(base_model_risk), 3),
            "final_risk_score": round(final_risk, 3),

            "clinical_flags": clinical_result.get("clinical_flags", []),
            "symptom_patterns": symptom_result.get("symptom_patterns", []),

            "risk_classification": risk_classification,

            "decision_intelligence": decision,
            "escalation_plan": escalation,

            "cdi_status": "ACTIVE",
            "system_layer": "CDI_CORE"
        }

    # ================== INTERNAL INTELLIGENCE ==================

    def _decision_logic(self, risk_classification, clinical_flags, symptom_patterns):
        """
        Converts risk + patterns into medical decisions
        """

        risk_level = risk_classification.get("risk_level")

        if risk_level == "LOW":
            return {
                "decision_level": "ROUTINE_CARE",
                "medical_priority": "LOW",
                "care_pathway": "Self-monitoring",
                "clinical_directive": "Lifestyle guidance + monitoring"
            }

        if risk_level == "MODERATE":
            return {
                "decision_level": "PRIMARY_CARE",
                "medical_priority": "MEDIUM",
                "care_pathway": "Clinic referral",
                "clinical_directive": "Primary care evaluation"
            }

        if risk_level == "HIGH":
            return {
                "decision_level": "SPECIALIST_CARE",
                "medical_priority": "HIGH",
                "care_pathway": "Specialist referral",
                "clinical_directive": "Specialist assessment required"
            }

        if risk_level == "CRITICAL":
            return {
                "decision_level": "EMERGENCY_CARE",
                "medical_priority": "IMMEDIATE",
                "care_pathway": "Hospital admission",
                "clinical_directive": "Emergency medical intervention"
            }

        return {
            "decision_level": "MANUAL_REVIEW",
            "medical_priority": "UNKNOWN",
            "care_pathway": "Clinical review",
            "clinical_directive": "Doctor review required"
        }

    def _escalation_logic(self, risk_classification, decision):
        """
        Controls escalation rules
        """

        risk_level = risk_classification.get("risk_level")
        urgency = risk_classification.get("urgency")

        if risk_level == "CRITICAL" or urgency == "IMMEDIATE":
            return {
                "escalation_required": True,
                "escalation_level": "EMERGENCY",
                "action": "Activate emergency protocol",
                "timeframe": "IMMEDIATE"
            }

        if risk_level == "HIGH":
            return {
                "escalation_required": True,
                "escalation_level": "URGENT",
                "action": "Fast-track referral",
                "timeframe": "24 HOURS"
            }

        if risk_level == "MODERATE":
            return {
                "escalation_required": False,
                "escalation_level": "NORMAL",
                "action": "Schedule clinical review",
                "timeframe": "72 HOURS"
            }

        return {
            "escalation_required": False,
            "escalation_level": "NONE",
            "action": "Routine monitoring",
            "timeframe": "ONGOING"
        }

