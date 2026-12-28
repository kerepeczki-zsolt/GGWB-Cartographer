"""Diagnostic only: reference filtering, OOD cause, detector/era bias.

Reads recorded experiment JSON files already on this branch. No threshold
is tuned here and no arm is adopted; the pre-registered bar is reported
against recorded numbers only.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BAR = {"rejection_min": 0.95, "known_recognition_min": 0.90,
       "high_confidence_error_max": 0.02,
       "improvement_requires": "high_confidence_error < 0.162 at known_recognition >= 0.831"}

def load(name):
    return json.loads((HERE / name).read_text())

def main():
    disputed = load("disputed28-summary.json")
    ablation = load("ablation-ood-result.json")
    experiment = load("experiment-70hz-result.json")
    recorded = ablation["directing_recorded"]
    # Reference filtering log: sure vs disputed/uncertain kept apart.
    filtering = {
        "sure_reference_counts": experiment["reference_counts"],
        "blind_test_counts_locked": experiment["blind_counts"],
        "disputed_band_excluded_from_reference": {
            "n": disputed["disputed"]["total"],
            "expert_band": disputed["band"],
            "by_model_top1": disputed["disputed"]["by_model_top1"],
            "high_confidence_ge_0.90": disputed["disputed"]["high_confidence_top1_ge_0.90"],
            "reason": "blind expert band, not consensus ground truth; kept as disputed zone only"},
        "proven_subpopulations": "0/40 proven; experimental subpopulation labels are not promoted to sure reference",
        "overlap": experiment["overlap"]}
    # OOD: no arm meets the bar at the recorded recognition level.
    eligible = [r for r in ablation["rows"] if r["known_recognition"] >= 0.831]
    best_eligible = min(eligible, key=lambda r: r["high_confidence_error"]) if eligible else None
    meas = experiment["baseline_o4v9"]["measurement75"]
    ood = {
        "recorded_directing": recorded, "pre_registered_bar": BAR,
        "bar_met": False,
        "best_arm_at_recorded_recognition": best_eligible,
        "measurement75_cause": {
            "true_labels_unseen_in_training": meas["true_labels"],
            "top1_in_true_label": meas["top1_in_true_label"],
            "mean_max_prob": meas["mean_max_prob"],
            "frac_max_prob_ge_0.90": meas["frac_max_prob_ge_0.90"],
            "pred_counts": meas["pred_counts"],
            "cause": "closed-set forced labelling of unseen classes; confidence is not evidence of membership"},
        "verdict": "no OOD arm adopted; threshold not retuned on disputed or measurement slices"}
    bias = {
        "era_detector_q_table": experiment["era_detector_q_table"],
        "detector_era_bias": experiment["detector_era_bias"],
        "separation": "Power_Line reference/blind are all L1 while Scattered_Light and No_Glitch controls are all H1, and the H1 Power_Line supplement is O3; detector/era effect cannot be separated from morphology with this material (O4 H1 Power_Line = 0)"}
    out = {"date": "2026-12-28", "status": "diagnostic, not adopted",
           "reference_filtering": filtering, "ood": ood, "bias_diagnosis": bias,
           "limits": {"gps_time": "N/A", "gps_reason_code": "missing_in_source",
                      "verified": False, "diagnostic_status": "unverified_no_aux",
                      "pages": "disabled pending licence clarification"}}
    (HERE / "reference-ood-bias-result.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"bar_met": False,
                      "best_eligible_high_confidence_error": best_eligible["high_confidence_error"],
                      "measurement_top1_in_true_label": meas["top1_in_true_label"]}, indent=2))

if __name__ == "__main__":
    main()
