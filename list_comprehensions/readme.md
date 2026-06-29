# List Comprehensions

A `list comprehension` is a compact way to build a new list from an existing one -- all on a single line.

Instead of writing a loop like this:

```py
levels = [10, 20, 30]
doubled = []
for level in levels:
    doubled.append(level * 2)
```

You can write the same thing in one line:

```py
levels = [10, 20, 30]
doubled = [level * 2 for level in levels]
```

Both produce `[20, 40, 60]`. The structure is always `expression for item in iterable`: the `expression` (here `level * 2`) is what gets added to the new list for each `item`.

## Filtering

You can add an `if` at the end to only keep *some* items:

```py
levels = [10, 20, 30]
high = [level for level in levels if level > 15]
```

This produces `[20, 30]` -- only the levels greater than `15` survive.

## Assignment

In Fantasy Quest, characters who reach the endgame earn a prestige bonus.

Complete the `get_endgame_levels` function. It takes a list of integer character `levels` and returns a **new** list, built with a single list comprehension, that:

1. Keeps only the levels that are `50` or higher (the endgame characters).
2. Adds a prestige bonus of `10` to each of those levels.

For example, given `[60, 45, 50, 12]`, the function should return `[70, 60]`.

## Tips

- You can filter *and* transform in the same comprehension. The order is always *expression* -> `for` -> `if`.
- A comprehension always returns a **new** list. It never changes the original one, so you don't need to copy `levels` first.