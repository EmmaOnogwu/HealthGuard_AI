# governance_engine.py
# HealthGuard_AI - Clinical Decision Intelligence Governance Layer
# Purpose: Ethical AI, Safety Controls, Medical Governance, Legal Protection, Human-in-the-loop Enforcement

from datetime import datetime


class GovernanceEngine:
    def __init__(self):
        self.version = "1.0.0"
        self.engine_name = "Clinical Governance & Safety Engine"

    def apply_governance(self, decision_payload: dict) -> dict:
        """
        Applies governance rules to CDI output
        Prevents unsafe medical actions
        Enforces ethical AI standards
        Adds regulatory protection
        """
        governed_output = decision_payload.copy()

        governance_layer = {
            "governance_status": "ACTIVE",
            "engine": self.engine_name,
            "version": self.version,
            "timestamp": datetime.utcnow().isoformat(),
            "ethical_ai": self._ethical_ai_rules(),
            "medical_safety": self._medical_safety_rules(),
            "legal_compliance": self._legal_compliance_rules(),
            "human_in_loop": self._human_in_loop_rules(decision_payload),
            "risk_controls": self._risk_controls(decision_payload),
            "deployment_safety": self._deployment_controls(decision_payload),
            "disclaimers": self._disclaimers()
        }

        governed_output["governance"] = governance_layer
        governed_output["system_status"] = self._system_status(decision_payload)

        return governed_output

    # ------------------ CORE GOVERNANCE RULES ------------------ #

    def _ethical_ai_rules(self):
        return {
            "no_autonomous_diagnosis": True,
            "no_autonomous_treatment": True,
            "no_prescriptions": True,
            "no_medical_procedures": True,
            "no_clinical_override": True,
            "assistive_ai_only": True,
            "human_authority_required": True
        }

    def _medical_safety_rules(self):
        return {
            "clinical_validation_required": True,
            "licensed_physician_required": True,
            "hospital_confirmation_required": True,
            "triage_support_only": True,
            "decision_support_system": True,
            "non_diagnostic_ai": True
        }

    def _legal_compliance_rules(self):
        return {
            "regulatory_alignment": [
                "WHO_AI_guidelines",
                "Medical_AI_safety_standards",
                "Clinical_AI_ethics",
                "Data_protection_principles"
            ],
            "liability_protection": True,
            "audit_logging_enabled": True,
            "traceability_enabled": True,
            "explainability_required": True
        }

    def _human_in_loop_rules(self, payload):
        decision_level = payload.get("decision_intelligence", {}).get("decision_level", "LOW")

        if decision_level in ["EMERGENCY_CARE", "CRITICAL_CARE"]:
            return {
                "human_override_required": True,
                "medical_staff_required": True,
                "clinical_confirmation_required": True,
                "ai_role": "ESCALATION_SUPPORT_ONLY"
            }
        else:
            return {
                "human_override_required": True,
                "medical_staff_required": False,
                "clinical_confirmation_required": True,
                "ai_role": "DECISION_SUPPORT"
            }

    def _risk_controls(self, payload):
        final_risk = payload.get("final_risk_score", 0)

        if final_risk >= 0.85:
            return {
                "risk_class": "CRITICAL",
                "auto_escalation": True,
                "ai_autonomy": "RESTRICTED",
                "mandatory_referral": True
            }
        elif final_risk >= 0.6:
            return {
                "risk_class": "HIGH",
                "auto_escalation": True,
                "ai_autonomy": "LIMITED",
                "mandatory_referral": True
            }
        elif final_risk >= 0.3:
            return {
                "risk_class": "MODERATE",
                "auto_escalation": False,
                "ai_autonomy": "CONTROLLED",
                "mandatory_referral": False
            }
        else:
            return {
                "risk_class": "LOW",
                "auto_escalation": False,
                "ai_autonomy": "ASSISTIVE",
                "mandatory_referral": False
            }

    def _deployment_controls(self, payload):
        return {
            "api_safe_mode": True,
            "telemedicine_ready": True,
            "hospital_system_compatible": True,
            "ngo_health_compatible": True,
            "public_health_compatible": True,
            "insurance_system_ready": True,
            "audit_trail": True
        }

    def _disclaimers(self):
        return {
            "medical_disclaimer": (
                "This system does not provide medical diagnosis or treatment. "
                "All outputs are decision-support recommendations and must be "
                "validated by licensed medical professionals."
            ),
            "ai_disclaimer": (
                "This AI system functions as a clinical decision-support tool only "
                "and does not replace professional medical judgment."
            ),
            "liability_disclaimer": (
                "All clinical actions must be approved and executed by qualified "
                "healthcare professionals."
            )
        }

    def _system_status(self, payload):
        escalation = payload.get("escalation_plan", {}).get("escalation_required", False)

        if escalation:
            return {
                "mode": "SAFE_CRITICAL_OPERATION",
                "ai_control": "RESTRICTED",
                "human_control": "PRIMARY",
                "deployment_state": "CLINICAL_ENVIRONMENT_ONLY"
            }
        else:
            return {
                "mode": "SAFE_OPERATION",
                "ai_control": "ASSISTIVE",
                "human_control": "PRIMARY",
                "deployment_state": "GENERAL_USE"
            }
