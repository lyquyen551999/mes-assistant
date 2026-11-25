from mes_data import INCIDENTS


def get_open_incidents():
    """Return the incidents whose status is not "resolved"."""
    result = []
    for incident in INCIDENTS:
        if incident["status"] != "resolved":
            result.append(incident)
    return result
