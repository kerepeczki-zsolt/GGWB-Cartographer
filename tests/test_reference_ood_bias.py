import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_reference_ood_bias_result():
    data = json.loads((ROOT / "exp" / "reference-ood-bias-result.json").read_text())
    assert data["status"] == "diagnostic, not adopted"
    assert data["ood"]["bar_met"] is False
    assert data["ood"]["measurement75_cause"]["top1_in_true_label"] == 0
    assert data["reference_filtering"]["disputed_band_excluded_from_reference"]["n"] == 28
    assert data["limits"]["verified"] is False
    assert data["limits"]["diagnostic_status"] == "unverified_no_aux"
