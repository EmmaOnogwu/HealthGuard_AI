from intelligence.clinical_reasoner import clinical_reasoning_engine

def clinical_fusion(patient_data, risk_output, diagnostic_output):
    """
    Unified Clinical Intelligence Fusion Engine
    Combines risk + diagnosis + reasoning into one clinical state
    """

    fusion_state = {
        "patient_profile": patient_data,
        "risk_assessment": risk_output,
        "diagnosis": diagnostic_output,
        "clinical_context": {},
        "priority_level": None,
        "clinical_decision": None,
        "alerts": [],
        "governance_flags": [],
        "audit_log": []
    }

    # ---------------------------
    # Priority Classification
    # ---------------------------
    confidence = diagnostic_output.get("confidence", 0)
    risk_score = risk_output.get("risk_score", 0)

    if confidence >= 0.8 or risk_score >= 0.8:
        fusion_state["priority_level"] = "CRITICAL"
    elif confidence >= 0.5 or risk_score >= 0.5:
        fusion_state["priority_level"] = "HIGH"
    else:
        fusion_state["priority_level"] = "MODERATE"

    # ---------------------------
    # Clinical Decision Logic
    # ---------------------------
    if fusion_state["priority_level"] == "CRITICAL":
        fusion_state["clinical_decision"] = "IMMEDIATE_HOSPITAL_REFERRAL"
    elif fusion_state["priority_level"] == "HIGH":
        fusion_state["clinical_decision"] = "URGENT_SPECIALIST_REVIEW"
    else:
        fusion_state["clinical_decision"] = "MONITOR_AND_FOLLOWUP"

    # ---------------------------
    # Alert System
    # ---------------------------
    fusion_state["alerts"].append({
        "type": "clinical",
        "level": fusion_state["priority_level"],
        "message": f"Primary diagnosis: {diagnostic_output.get('primary_diagnosis', 'Unknown')}"
    })

    # ---------------------------
    # Governance Hooks (future layers)
    # ---------------------------
    if fusion_state["priority_level"] == "CRITICAL":
        fusion_state["governance_flags"].append("HUMAN_REVIEW_REQUIRED")

    # ---------------------------
    # Audit Log
    # ---------------------------
    fusion_state["audit_log"].append("Fusion engine executed")

    # ---------------------------
    # 🧠 Intelligence Layer Injection
    # ---------------------------
    model_output = {
        "risk_score": risk_output.get("risk_score", 0),
        "risk_level": risk_output.get("risk_level", fusion_state["priority_level"]),
        "alert": fusion_state["priority_level"],
        "action": fusion_state["clinical_decision"],
        "confidence": diagnostic_output.get("confidence", 0.5)
    }

    intelligence_output = clinical_reasoning_engine(patient_data, model_output)

    fusion_state["clinical_intelligence"] = intelligence_output
    fusion_state["audit_log"].append("Clinical intelligence engine executed")

    return fusion_state

