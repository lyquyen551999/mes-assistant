from mes_tools import get_open_incidents


def test_get_open_incidents():
    result = get_open_incidents()
    assert len(result) == 2
    assert {incident["machine_code"] for incident in result} == {"CNC-02", "WELD-01"}
