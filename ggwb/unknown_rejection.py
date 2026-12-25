"""Open-set (unknown) rejection metrics and the project gate.

Honest status (2026-12-25, local adaptive material): rejection 63.0%,
known recognition 83.1%, high-confidence accepted unknowns 16.2%.
Gate: 95% / 90% / at most 2%. The gate is NOT met; this module exists so
every future round is measured the same way, not to claim success.
"""
from __future__ import annotations

GATE = {"rejection": 0.95, "known_recognition": 0.90,
        "high_confidence_error_max": 0.02}
CURRENT = {"rejection": 0.630, "known_recognition": 0.831,
           "high_confidence_error": 0.162}


def rejection_metrics(n_unknown: int, n_rejected: int, n_known: int,
                      n_known_correct: int,
                      n_high_confidence_accepted_unknown: int) -> dict:
    """Compute the three gate metrics from raw counts (no hidden rounding)."""
    for name, v in [("n_unknown", n_unknown), ("n_known", n_known)]:
        if v <= 0:
            raise ValueError(f"{name} must be positive")
    return {
        "rejection": n_rejected / n_unknown,
        "known_recognition": n_known_correct / n_known,
        "high_confidence_error":
            n_high_confidence_accepted_unknown / n_unknown,
    }


def gate_passed(metrics: dict) -> bool:
    """True only if all three gate conditions hold simultaneously."""
    return (metrics["rejection"] >= GATE["rejection"]
            and metrics["known_recognition"] >= GATE["known_recognition"]
            and metrics["high_confidence_error"]
            <= GATE["high_confidence_error_max"])
