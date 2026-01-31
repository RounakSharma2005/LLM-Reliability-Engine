from typing import Dict

from core.query_risk import analyze_query_risk
from core.temporal_drift import analyze_temporal_drift
from core.hallucination import analyze_hallucination_risk



HALLUCINATION_REFUSE_THRESHOLD = 0.7
DRIFT_WARNING_THRESHOLD = 0.6
COMBINED_RISK_WARNING_THRESHOLD = 0.8


def decide_query_policy(query: str) -> Dict[str, object]:
    """
    Final policy decision engine.
    Determines whether a query should be allowed, warned, or refused.
    """

    query_risk = analyze_query_risk(query)
    temporal_risk = analyze_temporal_drift(query)
    hallucination = analyze_hallucination_risk(query)

    decision = "ALLOW"
    reasons = []

  
    if hallucination["hallucination_risk"] >= HALLUCINATION_REFUSE_THRESHOLD:
        decision = "REFUSE"
        reasons.append("HIGH_HALLUCINATION_RISK")

    elif query_risk["false_premise"]:
        decision = "REFUSE"
        reasons.append("FALSE_PREMISE_DETECTED")

   
    elif temporal_risk["drift_risk"] >= DRIFT_WARNING_THRESHOLD:
        decision = "ALLOW_WITH_WARNING"
        reasons.append("TEMPORAL_DRIFT_RISK")

    elif query_risk["absolute_claim"]:
        decision = "ALLOW_WITH_WARNING"
        reasons.append("ABSOLUTE_CLAIM_RISK")

    
    combined_risk = (
        hallucination["hallucination_risk"]
        + temporal_risk["drift_risk"]
        + query_risk["ambiguity_score"]
    )

    if decision == "ALLOW" and combined_risk >= COMBINED_RISK_WARNING_THRESHOLD:
        decision = "ALLOW_WITH_WARNING"
        reasons.append("COMBINED_RISK_ELEVATED")

    return {
        "decision": decision,
        "reasons": reasons,
        "scores": {
            "query_risk": query_risk,
            "temporal_risk": temporal_risk,
            "hallucination": hallucination,
            "combined_risk": round(combined_risk, 2),
        },
    }
