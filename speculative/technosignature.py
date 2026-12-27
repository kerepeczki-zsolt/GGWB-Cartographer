"""SPECULATIVE — not part of the detector classifier.

Technosignature template branches: percentage + uncertainty only.

Five template branches are integrated against real noise. RAMAcraft and
unknown correlated burst passed an experimental gate; warp, Messenger and
GW-transmitter remain uncertain. An alien origin is NEVER asserted: the
output is a match percentage with uncertainty and a human-check flag.
"""
from __future__ import annotations

TEMPLATES = {
    "ramacraft": "experimental",
    "unknown_correlated_burst": "experimental",
    "warp": "uncertain",
    "messenger": "uncertain",
    "gw_transmitter": "uncertain",
}


def report(template: str, match_percent: float, uncertainty_percent: float) -> dict:
    """Build an honest template report; origin is always 'not asserted'."""
    if template not in TEMPLATES:
        raise ValueError(f"unknown template: {template!r}")
    if not 0.0 <= match_percent <= 100.0:
        raise ValueError("match_percent must be within [0, 100]")
    if uncertainty_percent < 0:
        raise ValueError("uncertainty_percent must be non-negative")
    return {
        "template": template,
        "level": TEMPLATES[template],
        "match_percent": match_percent,
        "uncertainty_percent": uncertainty_percent,
        "origin": "not asserted",
        "human_check_required": True,
    }
