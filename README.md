# Boot.dev Course Author Take-Home

Two sample lessons for the *Learn to Code in Python* course, written to match
Boot.dev's style, tone, and difficulty curve. Both lessons live in **Chapter 9:
Lists**, so they build only on concepts introduced earlier (variables, functions,
comparisons, loops, f-strings) and deliberately avoid dictionaries, sets, and type
hints, which come later in the course. Both reuse the Fantasy Quest character world
(names, levels, ranks) for continuity.

## Lessons

- `list_comprehensions/` -- building a new list in one line, with filtering.
- `enumerate/` -- looping with both index and value, including the `start` argument.

## Each lesson directory contains

- `readme.md` -- the lesson content (left-hand panel).
- `incomplete_main.py` -- starter code for the student.
- `complete_main.py` -- reference solution.
- `test_main.py` -- the test suite.

## Running the tests locally

The test suites import from `complete_main` but idea it suppose to import from `main`, matching the platform convention. To run a
lesson's tests against the solution:

```sh
cd list_comprehensions
cp complete_main.py
uv run test_main.py
rm main.py
```

> Note: `test_main.py` mirrors Boot.dev's `run_cases`/`submit_cases` pattern
