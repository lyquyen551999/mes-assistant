from fastapi.testclient import TestClient

from main import app
from eval_cases import CASES


def grade(case, reply, tools_used):
    problems = []
    if case["expected_tool"] not in tools_used:
        problems.append(f"wrong tool: expected {case['expected_tool']}, got {tools_used}")
    text = reply.lower()
    for word in case["must_contain"]:
        if word not in text:
            problems.append(f"missing: {word}")
    for word in case["must_not_contain"]:
        if word in text:
            problems.append(f"forbidden: {word}")
    return problems


def run_all():
    client = TestClient(app)
    passed = 0
    for case in CASES:
        response = client.post("/chat", json={"message": case["question"]})
        data = response.json()
        reply = data["reply"]
        tools_used = data["tools_used"]
        problems = grade(case, reply, tools_used)
        if problems:
            print("FAIL", case["question"])
            print("    tools_used: " + str(tools_used))
            print("    reply: " + reply[:300].replace("\n", " "))
        else:
            print("PASS", case["question"])
            print("    tools_used: " + str(tools_used))
            passed += 1
        for problem in problems:
            print("    - " + problem)
    print(f"Result: {passed}/{len(CASES)} passed")


if __name__ == "__main__":
    run_all()
