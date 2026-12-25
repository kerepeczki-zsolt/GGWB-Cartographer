import numpy as np
import pytest
from ggwb.diagnostics import channel_stats

def test_quiet_channel():
    rng = np.random.default_rng(0)
    x = rng.normal(0, 1, 64 * 100)
    s = channel_stats(x, fs=100, t0=0, center=32)
    assert s["ratio"] is not None and s["ratio"] < 3

def test_loud_glitch_detected():
    rng = np.random.default_rng(0)
    x = rng.normal(0, 1, 64 * 100)
    x[3150:3250] *= 50
    s = channel_stats(x, fs=100, t0=0, center=32)
    assert s["ratio"] > 10 and s["robust_z"] > 10

def test_too_short():
    with pytest.raises(ValueError):
        channel_stats(np.zeros(5), fs=100, t0=0, center=0)
