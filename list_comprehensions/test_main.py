# NOTE: This mirrors Boot.dev's run_cases/submit_cases harness, but you should
# copy the exact skeleton from a real lesson's main_test.py before submitting 
# the platform injects how run vs. submit cases are selected. Imports from `main`,
# so the platform's student file (main.py) is what gets tested.
from complete_main import get_endgame_levels

run_cases = [
    ([60, 45, 50, 12], [70, 60]),
    ([], []),
]

submit_cases = run_cases + [
    ([1, 2, 49], []),
    ([50, 100], [60, 110]),
    ([99, 99, 99], [109, 109, 109]),
    ([49, 50, 51], [60, 61]),
]


def test(levels, expected):
    print("---------------------------------")
    print(f"Inputs: levels = {levels}")
    print(f"Expecting: {expected}")
    try:
        result = get_endgame_levels(levels)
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