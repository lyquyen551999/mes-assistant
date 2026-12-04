import mes_tools
from mes_tools import AVAILABLE, TOOLS, get_incidents_by_machine, get_open_incidents


def test_get_open_incidents():
    result = get_open_incidents()
    assert len(result) == 2
    assert {incident["machine_code"] for incident in result} == {"CNC-02", "WELD-01"}


def test_available_runs_by_name():
    assert len(AVAILABLE["get_open_incidents"]()) == 2


def test_get_incidents_by_machine_cnc02():
    result = get_incidents_by_machine("CNC-02")
    assert len(result) > 0
    assert all(incident["machine_code"] == "CNC-02" for incident in result)


def test_get_incidents_by_machine_unknown():
    assert get_incidents_by_machine("ABC") == []


def test_available_runs_get_incidents_by_machine_with_arguments():
    arguments = {"machine_code": "CNC-02"}
    result = AVAILABLE["get_incidents_by_machine"](**arguments)
    assert len(result) > 0


def test_search_sop_joins_best_chunks(monkeypatch):
    def fake_search(question, chunks, top_k=2):
        return ["## 1. A", "## 2. B"]

    monkeypatch.setattr(mes_tools, "search", fake_search)
    assert mes_tools.search_sop("spindle") == "## 1. A\n\n## 2. B"


def test_tools_lists_search_sop():
    names = [tool["function"]["name"] for tool in TOOLS]
    assert "search_sop" in names


def test_available_runs_search_sop(monkeypatch):
    def fake_search(question, chunks, top_k=2):
        return ["## 1. A"]

    monkeypatch.setattr(mes_tools, "search", fake_search)
    arguments = {"question": "spindle"}
    assert AVAILABLE["search_sop"](**arguments) == "## 1. A"
