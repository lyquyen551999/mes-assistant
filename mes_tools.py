from mes_data import INCIDENTS
from rag import load_chunks, search


def get_open_incidents():
    """Return the incidents whose status is not "resolved"."""
    result = []
    for incident in INCIDENTS:
        if incident["status"] != "resolved":
            result.append(incident)
    return result


def get_incidents_by_machine(machine_code):
    """Return all incidents whose machine_code equals the given machine_code."""
    result = []
    for incident in INCIDENTS:
        if incident["machine_code"] == machine_code:
            result.append(incident)
    return result


def search_sop(question):
    """Return the 2 SOP chunks closest to the question, joined by a blank line."""
    best = search(question, load_chunks(), top_k=2)
    return "\n\n".join(best)


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_open_incidents",
            "description": "List incidents that are not resolved yet (status open or in_progress).",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_incidents_by_machine",
            "description": "List all incidents, any status, of one machine.",
            "parameters": {
                "type": "object",
                "properties": {
                    "machine_code": {
                        "type": "string",
                        "description": "Machine code, for example CNC-02.",
                    }
                },
                "required": ["machine_code"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_sop",
            "description": "Look up the standard operating procedure (SOP) for any question about what to do, how to fix, check or handle a problem on a machine, or how to perform a routine task. Use it for procedure and troubleshooting questions, not for incident data.",
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string",
                        "description": "The question about a procedure, for example: What should I do when the spindle overheats?",
                    }
                },
                "required": ["question"],
            },
        },
    },
]

AVAILABLE = {
    "get_open_incidents": get_open_incidents,
    "get_incidents_by_machine": get_incidents_by_machine,
    "search_sop": search_sop,
}
