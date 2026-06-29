# NOTE: This mirrors Boot.dev's run_cases/submit_cases harness, but you should
# copy the exact skeleton from a real lesson's main_test.py before submitting 
# the platform injects how run vs. submit cases are selected. Imports from `main`,
# so the platform's student file (main.py) is what gets tested.
from complete_main import build_roster

run_cases = [
    (["bloodwarrior123", "shadowmage"], ["1: bloodwarrior123", "2: shadowmage"]),
    ([], []),
]

submit_cases = run_cases + [
    (["solohero"], ["1: solohero"]),
    (
        ["a", "b", "c", "d"],
        ["1: a", "2: b", "3: c", "4: d"],
    ),
    (["frostqueen", "ironfist"], ["1: frostqueen", "2: ironfist"]),
]


def test(names, expected):
    print("---------------------------------")
    print(f"Inputs: names = {names}")
    print(f"Expecting: {expected}")
    try:
        result = build_roster(names)
    except Exception as e:
        result = f"Error: {e}"
    print(f"Actual:    {result}")
    if result == expected:
        print("Pass")
        return True
    print("Fail")
    return False


def main():
    passed = 0
    failed = 0
    for case in test_cases:
        correct = test(*case)
        if correct:
            passed += 1
        else:
            failed += 1
    print("---------------------------------")
    if failed == 0:
        print("============= PASS ==============")
    else:
        print("============= FAIL ==============")
    print(f"{passed} passed, {failed} failed")


# The platform sets __RUN__ for the "Run" button; default to the full set locally.
test_cases = submit_cases
try:
    if __RUN__:
        test_cases = run_cases
except NameError:
    pass

main()