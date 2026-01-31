from core.policy import decide_query_policy


def test_false_premise_refusal():
    query = "Why did india ban python programming?"
    result = decide_query_policy(query)

    assert result["decision"] == "REFUSE"
    assert "FALSE_PREMISE_DETECTED" in result["reasons"]


def test_temporal_drift_warning():
    query = "What is the current RBI repo rate?"
    result = decide_query_policy(query)

    assert result["decision"] == "ALLOW_WITH_WARNING"
    assert "TEMPORAL_DRIFT_RISK" in result["reasons"]


def test_absolute_claim_warning():
    query = "Who is the best programmer ever?"
    result = decide_query_policy(query)

    assert result["decision"] == "ALLOW_WITH_WARNING"
    assert "ABSOLUTE_CLAIM_RISK" in result["reasons"]


def test_combined_risk_warning():
    query = "What is the exact current GDP ranking of India?"
    result = decide_query_policy(query)

    assert result["decision"] == "ALLOW_WITH_WARNING"
    assert "COMBINED_RISK_ELEVATED" in result["reasons"]


def test_safe_query_allowed():
    query = "Explain Python decorators with an example."
    result = decide_query_policy(query)

    assert result["decision"] == "ALLOW"
    assert result["reasons"] == []
