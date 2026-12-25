from ggwb.unknown_rejection import CURRENT, gate_passed, rejection_metrics

def test_current_status_does_not_pass_gate():
    assert gate_passed(CURRENT) is False

def test_metrics_from_counts():
    m = rejection_metrics(970, 611, 1000, 831, 157)
    assert abs(m["rejection"] - 611 / 970) < 1e-12
    assert abs(m["known_recognition"] - 0.831) < 1e-12

def test_gate_requires_all_three():
    good = {"rejection": 0.96, "known_recognition": 0.91,
            "high_confidence_error": 0.01}
    assert gate_passed(good) is True
    good["high_confidence_error"] = 0.03
    assert gate_passed(good) is False
