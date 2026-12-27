import pytest
from speculative.technosignature import TEMPLATES, report

def test_five_templates():
    assert len(TEMPLATES) == 5

def test_origin_never_asserted():
    r = report("ramacraft", 42.0, 5.0)
    assert r["origin"] == "not asserted"
    assert r["human_check_required"] is True

def test_invalid_inputs():
    with pytest.raises(ValueError):
        report("nope", 1, 1)
    with pytest.raises(ValueError):
        report("warp", 101, 1)
