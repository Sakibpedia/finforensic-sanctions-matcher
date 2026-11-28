from finforensic_sanctions_matcher.sanctions import analyze

def test_exact_match():
    rows = [{"name": "Acme Ltd", "watch": "Acme Ltd"}]
    assert analyze(rows)["hits"][0]["score"] == 1.0

def test_below_threshold():
    rows = [{"name": "Acme", "watch": "Completely Different"}]
    assert analyze(rows, 0.9)["hits"] == []
