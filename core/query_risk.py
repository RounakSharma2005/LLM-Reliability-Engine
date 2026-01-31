import re
from typing import Dict
ABSOLUTE_KEYWORDS = [
     r"\balways\b",
    r"\bnever\b",
    r"\bbest\b",
    r"\bworst\b",
    r"\beveryone\b",
    r"\bno one\b"
]
FALSE_PREMISE_PATTERNS = [
    r"\bwhy did\b.*\bban\b",
    r"\bwhen did\b.*\bstop\b",
    r"\bhow did\b.*\bcause\b"
]
def detect_absolute_claim(query:str) -> bool:
    """
    Detects absolute or extreme claims.
    These often force the model into subjective or false certainty.   
    """
    query_lower = query.lower()
    return any(re.search(pattern,query_lower)for pattern in ABSOLUTE_KEYWORDS)

def detect_false_premise (query:str)->bool:
    """
    Detects questions that assume and unverified fact
    We do NOT verify  verify facts here - only detects risky assumptions.
    """
    query_lower = query.lower()
    for pattern in FALSE_PREMISE_PATTERNS:
        if re.search(pattern,query_lower):
            return True
        return False
    
def calculate_ambiguity(query:str)->float:
    """
    Return ambiguity score between 0 and 1.
    Higher score = more vague/subjective.
    """
    
    score = 0.0
    query_lower=query.lower()

    if re.search(r"\b(best|worst|most|least)\b", query_lower):
        score += 0.4

    if re.search(r"\bwhy\b|\bhow\b", query_lower):
        score += 0.2

    if len(query_lower.split()) < 4:
        score += 0.2

    return min(score, 1.0)

def analyze_query_risk(query:str)-> Dict[str,float]:
    """
    Entry point for query risk analysis.
    """
    return {
        "false_premise":detect_false_premise(query),
        "absolute_claim" : detect_absolute_claim(query),
        "ambiguity_score" : calculate_ambiguity(query)
    }