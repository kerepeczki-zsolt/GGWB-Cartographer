"""Gravity Spy-equivalent Q-transform spectrograms from public GWOSC data.

Follows the official Gravity Spy ``make_q_scans`` / ``plot_qtransform``
logic with GWpy ``TimeSeries.q_transform``: 16384 Hz, 64 s block,
frange (10, 2048) Hz, qrange (4, 64), whiten=True, windows
0.5/1.0/2.0/4.0 s, normalised energy clim (0, 25.5), log2 frequency axis.

Only public GWOSC reads. gwpy/matplotlib are optional extras, imported
lazily so the constants and helpers stay testable without them.
"""
from __future__ import annotations

WINDOWS = [0.5, 1.0, 2.0, 4.0]
FRANGE = (10, 2048)
QRANGE = (4, 64)
CLIM = (0, 25.5)
SAMPLE_FREQUENCY = 16384
BLOCK_TIME = 64
DETECTORS = {"H1": "Hanford", "L1": "Livingston", "V1": "VIRGO"}


def era_title(ifo: str, gps: float) -> str:
    """Panel title like the real Gravity Spy images, e.g. 'Hanford - O3'.

    Era boundaries are approximate and affect only the title, not the data.
    """
    if ifo not in DETECTORS:
        raise ValueError(f"unknown detector: {ifo!r}")
    if gps < 1137250000:
        era = "O1"
    elif gps < 1187733618:
        era = "O2"
    elif gps < 1269363618:
        era = "O3"
    else:
        era = "O4"
    return f"{DETECTORS[ifo]} - {era}"


def fetch_block(ifo: str, gps: float, sample_rate: int = SAMPLE_FREQUENCY,
                block: int = BLOCK_TIME):
    """Fetch the official 64 s public GWOSC strain block around an event."""
    from gwpy.timeseries import TimeSeries  # optional extra

    start = round(gps - block / 2)
    data = TimeSeries.fetch_open_data(ifo, start, start + block,
                                      sample_rate=sample_rate, cache=True)
    if data.sample_rate.value != SAMPLE_FREQUENCY:
        data = data.resample(SAMPLE_FREQUENCY)
    return data.astype("float64")
