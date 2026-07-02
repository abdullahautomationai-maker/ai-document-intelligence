from app.services.ai_service import _safe_parse_json_object


def test_parse_valid_json():
    raw = '{"key_points": ["point1"], "keywords": ["kw1"], "important_dates": [], "people_mentioned": []}'
    result = _safe_parse_json_object(raw)
    assert result["key_points"] == ["point1"]
    assert result["keywords"] == ["kw1"]


def test_parse_json_with_surrounding_text():
    raw = 'Here is the result: {"key_points": ["p1"], "keywords": [], "important_dates": [], "people_mentioned": []} done.'
    result = _safe_parse_json_object(raw)
    assert result["key_points"] == ["p1"]


def test_parse_invalid_json_returns_defaults():
    raw = "this is not json at all"
    result = _safe_parse_json_object(raw)
    assert result["key_points"] == []
    assert result["keywords"] == []
    assert result["important_dates"] == []
    assert result["people_mentioned"] == []