import pytest
from ggwb.clients import aux_channel_counts, gwosc_event_url

def test_event_url():
    assert "GW150914" in gwosc_event_url("GW150914")

def test_invalid_event():
    with pytest.raises(ValueError):
        gwosc_event_url("../etc")

def test_aux_counts_honest_subset():
    c = aux_channel_counts()
    assert c["O3"] == {"H1": 40, "L1": 46}
    assert c["O4"] == {"H1": 14, "L1": 11}
