from run_evals import grade

CASE = {
    "question": "What should I do when the spindle overheats?",
    "expected_tool": "search_sop",
    "must_contain": ["feed hold", "15 minutes"],
    "must_not_contain": ["router"],
}


def test_all_good_gives_empty_list():
    reply = "Press feed hold and wait 15 minutes before restarting."
    assert grade(CASE, reply, ["search_sop"]) == []


def test_wrong_tool():
    reply = "Press feed hold and wait 15 minutes before restarting."
    problems = grade(CASE, reply, ["get_open_incidents"])
    assert problems == [
        "wrong tool: expected search_sop, got ['get_open_incidents']"
    ]


def test_missing_word():
    reply = "Press feed hold and restart right away."
    assert grade(CASE, reply, ["search_sop"]) == ["missing: 15 minutes"]


def test_forbidden_word():
    reply = "Press feed hold, wait 15 minutes, then check the router."
    assert grade(CASE, reply, ["search_sop"]) == ["forbidden: router"]


def test_uppercase_reply_still_matches():
    reply = "PRESS FEED HOLD AND WAIT 15 MINUTES BEFORE RESTARTING."
    assert grade(CASE, reply, ["search_sop"]) == []
