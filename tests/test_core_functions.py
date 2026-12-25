# -*- coding: utf-8 -*-
"""Egységtesztek a core_functions jelfeldolgozó maghoz.

Szintetikus jelekkel dolgozunk, valódi LIGO-adat nélkül, így a tesztek
bárhol lefutnak:  python -m pytest tests/test_core_functions.py
"""

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ggwb.core_functions import (  # noqa: E402
    apply_bandpass_filter,
    butter_bandpass,
    calculate_cross_correlation,
    whiten_signal,
)

FS = 4096


def sine(freq, seconds=2.0, amplitude=1.0):
    t = np.arange(int(FS * seconds)) / FS
    return amplitude * np.sin(2 * np.pi * freq * t)


def rms(x):
    return float(np.sqrt(np.mean(np.square(x))))


def test_butter_bandpass_coefficients():
    b, a = butter_bandpass(30, 300, FS, order=4)
    assert len(b) == len(a) == 9  # 4. rendű sáváteresztő -> 8. rendű polinom
    assert np.all(np.isfinite(b)) and np.all(np.isfinite(a))


def test_bandpass_keeps_inband_and_reduces_outofband():
    inband = sine(100, seconds=4.0)
    outband = sine(1000, seconds=4.0)
    filtered_in = apply_bandpass_filter(inband, 30, 300, FS)
    filtered_out = apply_bandpass_filter(outband, 30, 300, FS)
    # A sávon belüli jel lényegében megmarad (a széleken van tranziens).
    assert rms(filtered_in[FS:-FS]) > 0.8 * rms(inband[FS:-FS])
    # A sávon kívüli jel erősen csillapodik.
    assert rms(filtered_out[FS:-FS]) < 0.05 * rms(outband[FS:-FS])


def test_bandpass_rejects_invalid_band():
    with pytest.raises(ValueError):
        apply_bandpass_filter(sine(100), 300, 30, FS)


def test_whiten_signal_shape_and_finiteness():
    rng = np.random.default_rng(42)
    data = rng.normal(size=FS * 4) + 5.0 * sine(60, seconds=4.0)
    whitened = whiten_signal(data, FS, dt=1.0)
    assert whitened.shape == data.shape
    assert np.all(np.isfinite(whitened))


def test_whiten_reduces_strong_line_dominance():
    rng = np.random.default_rng(42)
    data = rng.normal(size=FS * 4) + 20.0 * sine(60, seconds=4.0)
    whitened = whiten_signal(data, FS, dt=1.0)

    def line_share(x):
        spectrum = np.abs(np.fft.rfft(x)) ** 2
        freqs = np.fft.rfftfreq(len(x), d=1 / FS)
        near_line = spectrum[(freqs > 55) & (freqs < 65)].sum()
        return near_line / spectrum.sum()

    assert line_share(whitened) < line_share(data)


def test_cross_correlation_identical_signals_peak_at_center():
    rng = np.random.default_rng(42)
    signal = rng.normal(size=2048)
    corr = calculate_cross_correlation(signal, signal.copy())
    assert corr.shape == signal.shape
    assert np.argmax(corr) == len(signal) // 2
    assert corr[len(signal) // 2] == pytest.approx(1.0, abs=0.05)


def test_cross_correlation_unequal_lengths_and_constant_signal():
    rng = np.random.default_rng(42)
    corr = calculate_cross_correlation(rng.normal(size=1000), rng.normal(size=800))
    assert corr.shape == (800,)
    assert np.all(np.isfinite(corr))
    # Konstans jelnél a normalizálás nem okozhat NaN-t vagy végtelent.
    corr_const = calculate_cross_correlation(np.ones(500), np.ones(500))
    assert np.all(np.isfinite(corr_const))
