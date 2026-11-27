from mes_tools import AVAILABLE, get_open_incidents


def test_get_open_incidents():
    result = get_open_incidents()
    assert len(result) == 2
    assert {incident["machine_code"] for incident in result} == {"CNC-02", "WELD-01"}


def test_available_runs_by_name():
    assert len(AVAILABLE["get_open_incidents"]()) == 2
