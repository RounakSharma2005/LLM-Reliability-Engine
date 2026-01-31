import re
from typing import Dict 
TIME_KEYWORDS = [
    r"\bcurrent\b",
    r"\blatest\b",
    r"\btoday\b",
    r"\bnow\b",
    r"\brecent\b"
]
TIME_SENSITIVE_DOMAINS = [
    r"\blaw\b",
    r"\bpolicy\b",
    r"\brate\b",
    r"\bprice\b",
    r"\branking\b",
    r"\brepo\b"
]
YEAR_PATTERN = r"\b(19\d{2}|20\d{2})\b"
def detect_time_sensitivity(query:str)-> bool:
    """
    Detects explicit time-related wording.
    """
    query_lower = query.lower()
    return any(re.search(pattern,query_lower)for pattern in TIME_KEYWORDS)

def detect_time_sensitive_domain(query:str)-> bool:
    """
    Detects domains where outdated knowledge is risky."""
    query_lower = query.lower()
    return any(re.search(pattern,query_lower)for pattern in TIME_SENSITIVE_DOMAINS)

def has_explicit_time_anchor(query: str) -> bool:
    """
    Checks whether the query specifies a year or da
    """
    return bool(re.search(YEAR_PATTERN,query))

def calculate_drift_risk(query: str) -> float:
    """
    Returns drift risk score between 0 and 1.
    """
    score = 0.0

    time_sensitive = detect_time_sensitivity(query)
    risky_domain = detect_time_sensitive_domain(query)
    anchored = has_explicit_time_anchor(query)

    if time_sensitive:
        score += 0.4

    if risky_domain:
        score += 0.4

    if (time_sensitive or risky_domain) and not anchored:
        score += 0.3

    return min(score, 1.0)
def analyze_temporal_drift(query: str) -> Dict[str, float]:
    """
    Entry point for temporal drift analysis.
    """
    time_sensitive = (
        detect_time_sensitivity(query)
        or detect_time_sensitive_domain(query)
    )

    return {
        "time_sensitive": float(time_sensitive),
        "drift_risk": calculate_drift_risk(query)
    }
