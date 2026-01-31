import re
from typing import Dict

NUMERIC_PATTERN = r"\b\d+(\.\d+)?%?\b"

CERTAINTY_KEYWORDS = [
    r"\bdefinitely\b",
    r"\bexactly\b",
    r"\bguaranteed\b",
    r"\bproven\b",
    r"\bno doubt\b"
]

# Capitalized multi-word entities only (e.g., "Albert Einstein")
NAMED_ENTITY_PATTERN = r"\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)+\b"


def detect_numeric_specificity(query: str) -> bool:
    """
    Detects over-specific numeric demands (not counts or versions).
    """
    if re.search(r"\b(version|top|example|chapter)\b", query.lower()):
        return False
    return bool(re.search(NUMERIC_PATTERN, query))


def detect_strong_certainty(query: str) -> bool:
    """
    Detects language that pushes the model toward false certainty.
    """
    query_lower = query.lower()

    # Ignore instructional intent
    if re.search(r"\b(explain|describe|define)\b", query_lower):
        return False

    return any(re.search(pattern, query_lower) for pattern in CERTAINTY_KEYWORDS)


def detect_ungrounded_entities(query: str) -> bool:
    """
    Detects named entities without grounding context (heuristic).
    """
    entities = re.findall(NAMED_ENTITY_PATTERN, query)

    if not entities:
        return False

    # Questions explicitly about a person are usually safe
    if re.search(r"\bwho is\b|\bbiography\b", query.lower()):
        return False

    return True


def calculate_hallucination_risk(query: str) -> float:
    """
    Returns hallucination risk score between 0 and 1.
    """
    score = 0.0

    if detect_numeric_specificity(query):
        score += 0.3

    if detect_strong_certainty(query):
        score += 0.3

    if detect_ungrounded_entities(query):
        score += 0.4

    return min(score, 1.0)


def analyze_hallucination_risk(query: str) -> Dict[str, object]:
    """
    Entry point for hallucination risk analysis.
    """
    return {
        "hallucination_risk": calculate_hallucination_risk(query),
        "signals": {
            "numeric_specificity": detect_numeric_specificity(query),
            "strong_certainty": detect_strong_certainty(query),
            "ungrounded_entities": detect_ungrounded_entities(query),
        }
    }
