"""Quickstart for the GGWB-Cartographer signal-processing core.

Uses synthetic data only; no detector data, account, or network access
is required. The system is experimental: 41/63 active classes passing,
known recognition 83.1%, unknown rejection 63.0% against a 95% gate
(not met). See README.md for the full honest status.
"""

import numpy as np

from ggwb.clients import aux_channel_counts
from ggwb.core_functions import apply_bandpass_filter, whiten_signal
from ggwb.spectrogram import WINDOWS, era_title
from ggwb.technosignature import report as technosignature_report
from ggwb.unknown_rejection import CURRENT, GATE, gate_passed


def main() -> None:
    rng = np.random.default_rng(42)
    fs = 4096
    t = np.arange(fs) / fs
    signal = rng.normal(0.0, 1.0, fs) + 2.0 * np.sin(2 * np.pi * 150 * t)

    filtered = apply_bandpass_filter(signal, 100, 200, fs)
    whitened = whiten_signal(filtered, fs)
    print(f"synthetic signal: {signal.size} samples at {fs} Hz")
    print(f"bandpass 100-200 Hz -> whitened RMS {np.sqrt(np.mean(whitened**2)):.3f}")

    print(f"spectrogram windows (s): {WINDOWS}")
    print(f"era title example: {era_title('H1', 1187008882.4)}")
    print(f"public auxiliary channels: {aux_channel_counts()}")

    print(f"unknown-rejection gate: {GATE}")
    print(f"current (adaptive material): {CURRENT}")
    print(f"gate passed: {gate_passed(CURRENT)}")  # False: 63.0% < 95%

    print(technosignature_report("ramacraft", 62.0, 15.0))


if __name__ == "__main__":
    main()
