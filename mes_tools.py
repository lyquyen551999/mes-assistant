from mes_data import INCIDENTS


def get_open_incidents():
    """Return the incidents whose status is not "resolved"."""
    result = []
    for incident in INCIDENTS:
        if incident["status"] != "resolved":
            result.append(incident)
    return result


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_open_incidents",
            "description": "List incidents that are not resolved yet (status open or in_progress).",
            "parameters": {"type": "object", "properties": {}},
        },
    }
]

AVAILABLE = {"get_open_incidents": get_open_incidents}
