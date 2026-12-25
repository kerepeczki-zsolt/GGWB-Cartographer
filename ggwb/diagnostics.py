"""Auxiliary-channel diagnostics: robust glitch-window vs baseline stats.

Public auxiliary data only (GWOSC subset: O3 H1 40 / L1 46 channels,
O4 H1 14 / L1 11). The full ~200,000 channels per detector are not public
and are not claimed here.
"""
from __future__ import annotations

import struct
import zlib

import numpy as np


def read_aux_frame(path: str) -> dict:
    """Minimal GWF reader: extract zlib-compressed float32 FrVect channels."""
    with open(path, "rb") as fh:
        d = fh.read()
    off, out = 40, {}
    while off + 16 <= len(d):
        ln = struct.unpack_from("<q", d, off)[0]
        if ln < 16 or off + ln > len(d):
            break
        if d[off + 8] == 1 and d[off + 9] == 20:  # FrVect
            name = d[off + 16:d.index(b"\0", off + 16)].decode()
            z = d.find(b"x\x9c", off, off + ln)
            if z > 0:
                raw = zlib.decompress(d[z:off + ln])
                out[name] = np.frombuffer(raw, dtype="<f4").astype(np.float64)
        off += ln
    return out


def channel_stats(x, fs: float, t0: float, center: float,
                  glitch_half: float = 0.3) -> dict:
    """RMS in 0.1 s windows; robust (median/MAD) glitch vs baseline compare.

    Returns fs, baseline median RMS, glitch-window max RMS, their ratio and
    a robust z-score. ``None`` values mean the glitch window was empty.
    """
    x = np.asarray(x, dtype=np.float64)
    n = int(0.1 * fs)
    if n < 1 or len(x) < n:
        raise ValueError("series too short for 0.1 s windows")
    m = len(x) // n
    rms = np.sqrt(np.mean(x[:m * n].reshape(m, n) ** 2, axis=1))
    t = t0 + (np.arange(m) + 0.5) * 0.1
    base = rms[(t < center - 5) | (t > center + 5)]
    if len(base) == 0:
        raise ValueError("no baseline windows outside +/-5 s")
    med = float(np.median(base))
    mad = float(np.median(np.abs(base - med)) * 1.4826 + 1e-30)
    g = rms[np.abs(t - center) <= glitch_half]
    gmax = float(g.max()) if len(g) else None
    return {
        "fs": fs,
        "baseline_median_rms": med,
        "glitch_max_rms": gmax,
        "ratio": (gmax / med) if gmax is not None and med else None,
        "robust_z": ((gmax - med) / mad) if gmax is not None else None,
    }
