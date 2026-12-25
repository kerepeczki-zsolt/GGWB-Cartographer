"""Read-only public-data clients (GWOSC, Zooniverse/Gravity Spy).

No writes, no submissions, no external messages: these helpers only build
public URLs and parse public responses. Network access is the caller's
explicit choice.
"""
from __future__ import annotations

GWOSC_BASE = "https://gwosc.org"
ZOONIVERSE_API = "https://www.zooniverse.org/api"


def gwosc_event_url(event: str) -> str:
    """Public GWOSC event page URL for a named event, e.g. 'GW150914'."""
    if not event or not event.replace("-", "").isalnum():
        raise ValueError(f"invalid event name: {event!r}")
    return f"{GWOSC_BASE}/eventapi/html/GWTC-1-confident/{event}/"


def aux_channel_counts() -> dict:
    """Public auxiliary-channel subset actually available (not the full set)."""
    return {"O3": {"H1": 40, "L1": 46}, "O4": {"H1": 14, "L1": 11}}
