CASES = [
    {
        "question": "What incidents has machine CNC-02 had?",
        "expected_tool": "get_incidents_by_machine",
        "must_contain": ["spindle", "overheat", "vibration"],
        "must_not_contain": ["encoder", "hydraulic", "milling cutter"],
    },
    {
        "question": "Show me all incidents for WELD-01.",
        "expected_tool": "get_incidents_by_machine",
        "must_contain": ["wire feed", "encoder"],
        "must_not_contain": ["spindle", "hydraulic", "light curtain"],
    },
    {
        "question": "Which incidents are still open right now?",
        "expected_tool": "get_open_incidents",
        "must_contain": ["cnc-02", "weld-01", "vibration", "encoder"],
        "must_not_contain": ["hydraulic oil leak", "light curtain", "milling cutter"],
    },
    {
        "question": "According to the SOP, what should I do when the spindle overheats on a CNC lathe?",
        "expected_tool": "search_sop",
        "must_contain": ["feed hold", "15 minutes"],
        "must_not_contain": ["drill press", "router"],
    },
    {
        "question": "The spindle on the CNC lathe is overheating. What should I do?",
        "expected_tool": "search_sop",
        "must_contain": ["feed hold", "15 minutes"],
        "must_not_contain": ["drill press", "router"],
    },
    {
        "question": "What is the procedure for a hydraulic oil leak on the press?",
        "expected_tool": "search_sop",
        "must_contain": ["absorbent", "hydraulic pump"],
        "must_not_contain": ["drill press", "router"],
    },
    {
        "question": "My CNC lathe spindle is getting really hot. How do I fix it?",
        "expected_tool": "search_sop",
        "must_contain": ["feed hold", "15 minutes"],
        "must_not_contain": ["drill press", "router"],
    },
    {
        "question": "What incidents has machine LASER-01 had?",
        "expected_tool": "get_incidents_by_machine",
        "must_contain": [],
        "must_not_contain": ["spindle", "vibration", "encoder", "wire feed", "milling cutter", "light curtain", "hydraulic"],
    },
]
