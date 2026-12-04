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
