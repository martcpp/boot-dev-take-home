# enumerate()

When you loop over a list, sometimes you need the **value** *and* its **position** (its index) at the same time.

You *could* do it with `range()` and `len()`:

```py
names = ["bloodwarrior123", "shadowmage"]
for i in range(len(names)):
    name = names[i]
    print(i, name)
```

That works, but it's noisy -- you have to reach back into the list with `names[i]` yourself. `enumerate()` does it for you:

```py
names = ["bloodwarrior123", "shadowmage"]
for i, name in enumerate(names):
    print(i, name)
```

Each time through the loop, `enumerate()` hands you a pair: the index `i` and the value `name`. We unpack that pair into two variables right in the `for` line.

## Counting from a different number

By default the index starts at `0`. Pass a `start` value to begin somewhere else:

```py
names = ["bloodwarrior123", "shadowmage"]
for rank, name in enumerate(names, start=1):
    print(rank, name)
```

Now the first character is numbered `1` instead of `0` -- handy when the number is meant for a human to read.

## Assignment

Fantasy Quest needs a ranked roster for the leaderboard.

Complete the `build_roster` function. It takes a list of character `names` that is already ordered from highest rank to lowest, and returns a **new** list of strings where each name is labeled with its rank, starting at `1`.

For example, given `["bloodwarrior123", "shadowmage"]`, the function should return:

```py
["1: bloodwarrior123", "2: shadowmage"]
```

## Tips

- `enumerate()` gives you two values each loop. Unpack them with `for index, value in ...`.
- The `start` argument only changes the counter. It does **not** skip or reorder any items in the list.
- I recommend an `f-string` to build each label, like `f"{rank}: {name}"`.