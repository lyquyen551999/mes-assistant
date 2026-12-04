import sys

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


def check_case(client, case):
    response = client.post("/chat", json={"message": case["question"]})
    data = response.json()
    reply = data["reply"]
    tools_used = data["tools_used"]
    problems = grade(case, reply, tools_used)
    return problems, reply, tools_used


def run_all():
    client = TestClient(app)
    passed = 0
    for case in CASES:
        problems, reply, tools_used = check_case(client, case)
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


def run_many(times=5):
    client = TestClient(app)
    counts = []
    for case in CASES:
        k = 0
        reasons = {}
        for _ in range(times):
            problems, reply, tools_used = check_case(client, case)
            if not problems:
                k += 1
            else:
                for problem in problems:
                    reasons[problem] = reasons.get(problem, 0) + 1
        counts.append((case["question"], k, reasons))
    total = 0
    for question, k, reasons in counts:
        print(f"{k}/{times}  {question}")
        for problem, n in reasons.items():
            print(f"    {n}x {problem}")
        total += k
    print(f"Overall: {total}/{len(CASES) * times} passed")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "many":
        run_many()
    else:
        run_all()
