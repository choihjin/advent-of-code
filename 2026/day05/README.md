# 2026 Day 5

Problem: https://adventofcode.com/2026/day/5

<!-- Do not copy the puzzle text or input here (https://adventofcode.com/about) -->

## Part 1

- Approach: brute force. `product(buttons, repeat=i)` generates every sequence of 0 to 3 button presses (with 9 buttons, 1 + 9 + 81 + 729 = 820 sequences). `compute` starts from `"0"` and presses them in order, and the results go into a set that is summed with `sum`. The display stays a string and becomes an `int` only for the buttons that need arithmetic (`*`, `/`, `oct`). Appending a digit button `[A]` with `str(int(res + op))` turns `"09"` into `9` when the display is `"0"`, so the 0 rule needs no special case.
- Complexity: O(b³) (b = buttons). Runs in under 0.1 s.

## Part 2

- Approach: there is no limit on the number of presses, but the display holds at most 4 digits, so the value is always one of 0 to 9999. However it was reached, the same display value leads to the same future. So treat values as vertices and buttons as edges, and run BFS from `0`. `compute(cur, op)` presses a single button on the current value and returns `cur` unchanged if the result is longer than 4 digits (the button does nothing). That value is already visited, so it does not enter the queue again. The visited values are collected in the set `seen`, and the answer is `sum(seen)`.
- Complexity: O(V × b) (V ≤ 10,000). At most 90,000 calls to `compute`, about 0.06 s.

## What I learned

- `itertools.combinations` picks distinct elements without order. To press the same button several times with order mattering, use `product(..., repeat=i)`. On the example that was 42 vs 259 sequences.
- `/` is always float division (`9 / 2 == 4.5`). To round down like C++ `int / int`, use `//`.
- Python strings are immutable. Writing `res[:-1]` on its own or assigning to the loop variable (`ch = ...`) leaves the original string unchanged. Store the result back, as in `res = res.replace(a, b)`.
- `"1->9"[1]` is `'-'`. Use `a, b = op.split("->")`. `op[1]` is a single character, so use `op[1:]` for numbers with several digits.
- `oct(9)` is `'0o11'`, so `[2:]` removes the prefix. The `[oct]` button reads the octal digits back as a decimal number, so the value really changes.
- `res[:-1] or "0"`: removing the last digit of a one-digit string leaves an empty string (falsy), which becomes `"0"`. Same idea as `% 6 or 6` on Day 2.
- The state is what the display shows, not how many buttons were pressed. With a finite number of states, BFS finishes even when presses are unlimited.
- `deque.popleft()` returns the value it removes. No need for separate `front()` and `pop()` calls as in C++.
- `[0] * n` is safe. Integers are immutable, so assigning to one cell changes only that cell. `[set()] * k` on Day 4 was a problem because a set is mutable and all the cells shared one.
- Keeping visited values in a set means there is no size to choose, and the total is just `sum(seen)`.
