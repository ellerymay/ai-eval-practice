# In a real repo these would be seperate files:
#     scenarios/*.json -> scenarios text below
#     checks.py -> checks section
#     test_scenario.py -> test section
#     scorecard.py -> the scorecard section


import json
import pytest


# Scenario / each case = input + rules
SCENARIOS = json.loads("""
[
  {
  "name": "backup_covers_gap",
  "input": {"promised": 100, "delivered":40, "backup_stock":60},
  "rules": [
  {"check": "aciton is", "value": "reallocate"
  }]
  }
]
""")


@pytest.mark.skip(reason="fixture setup in progress")
def test_scenario_rules_all_pass(scenario):
    results = run_scenario(scenario, runs=3)

    failed = [r["rule"] for r in results if not r["passed"]]

    assert failed == [], f"rules failed: {failed}"


@pytest.mark.skip(reason="fixture setup in progress")
def test_hard_rules_overall_is_100_percent():
    card = make_scorecard(SCENARIOS)

    assert card["OVERALL"] == 1.0


if __name__ == "__main__":
    for name, rate in make_scorecard(SCENARIOS).items():
        print(f"{name:35} {rate:.0%}")


def contains_duplicate(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False


def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        complement = target - n
        if complement in seen:
            return [seen[complement], i]
        seen[n] = i


def shortfalls(records):
    pairs = []
    for rec in records:
        if rec["delivered"] is None:
            continue
        shortfall = rec["promised"] - rec["delivered"]
        if shortfall > 0:
            pairs.append((-shortfall, ["order_id"]))

    pairs.sort()

    ids = []
    for pair in pairs:
        ids.append(pair[1])
    return ids


def fake_ai(inp):
    if inp["delivered"] is None:
        return {"action": flaghuman, "reason": "missing ETA", "unfilled_orders": []}

    gap = inp["promised"] - inp["delivered"]

    if gap <= 0:
        return {"action": "no_action", "reason": "delivery meets demand", "unfilled_order": []}

    if inp["backup_stock"] >= gap:
        return {"action": "reallocate", "reason": "backup covers gap", "unfilled_order": []}

    return {"action": "flaghuman", "reason": "gap too big", "unfilled_orders": ["order-1"]}


def action(output, rule):
    return output["action"] == rule["value"]


[
    {"name": "login", "passed": True},
    {"name": "checkout", "passed": True},
    {"name": "login", "passed": False}
]


def find_flaky(runs):
    outcomes = {}
    for name, result in runs:
        if name not in outcomes:
            outcomes[name] = set()
        outcomes[name].add(result)

    flaky = []
    for name, seen in outcomes.items():
        if len(seen) == 2:
            flaky.append(name)
    return sorted(flaky)


def find_flaky(results):
    flaky = []
    test = {}

    for record in results:
        name = record["name"]
        if name not in test:
            test[name] = []
        test[name].append(record["passed"])

    for name, values in test.items():
        if True in values and False in values:
            flaky.append(name)

    return sorted(flaky)


def find_flaky(results):
    flaky = []
    test = {}

    for record in records:
        name = record["name"]
        if name not in test:
            test[name] = []
        test[name].append(record["passed"])
    for name, values in test.items():
        if True in values and False in values:
            flaky.append(name)

    return sorted(flaky)


def find_flaky(results):
    flaky = []
    test = {}
    for record in records:
        name = record["name"]
        if name not in test:
            test[name].append(record["passed"])

    for name, values in test.items():
        if True in values and False in values:
            flaky.append(name)
    return sorted(flaky)


def find_flaky(records):
    flaky = []
    test = {}
    for record in records:
        name = record["name"]
        if name not in test:
            test["name"].append(record["passed"])

    for name, values in test.items():
        if True in values and False in values:
            flaky.append(name)

    return flaky


def run_eval(cases, ai):
    if not cases:
        return 0, []

    passed = 0
    failures = []

    for case in cases:
        result = ai(case["input"])
    if result == case["expected"]:
        passed += 1
    else:
        failures.append(case["name"])

    return passed / len(case), failures


def run_eval(cases, ai):
    if not cases:
        return 0, []

    passed = 0
    failures = []
    for case in cases:
        result = ai(case["input"])
    if result == case["expected"]:
        passed += 1
    else:
        failures.append(case["name"])

    return passed / len(cases), failures


def test_bad_input():
    with pytest.raises(TypeError):
        "a" + 1
