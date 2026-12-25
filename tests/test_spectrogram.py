import pytest
from ggwb.spectrogram import WINDOWS, era_title

def test_windows():
    assert WINDOWS == [0.5, 1.0, 2.0, 4.0]

def test_era_title():
    assert era_title("H1", 1126259462) == "Hanford - O1"
    assert era_title("L1", 1238171553) == "Livingston - O3"
    assert era_title("V1", 1400000000) == "VIRGO - O4"

def test_unknown_detector():
    with pytest.raises(ValueError):
        era_title("X1", 1238171553)
