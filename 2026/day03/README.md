# 2026 Day 3

Problem: https://adventofcode.com/2026/day/3

<!-- Do not copy the puzzle text or input here (https://adventofcode.com/about) -->

## Part 1

- Approach: straightforward implementation. Loop over every distance between corners `d` (1 to n-1) and every top-left corner `(r, c)`, and check that `lines[r][c]`, `lines[r + d][c]`, `lines[r][c + d]`, and `lines[r + d][c + d]` are all `"#"`.
- Complexity: O(n³). A 141×141 input has about 920,000 candidates and runs in 0.05 s.

## Part 2

- Approach: if one side moves by `(a, b)`, the tilted square fits exactly inside a grid-aligned box with side `d = a + b`. For each `d`, generate `(a, b)` with `zip(range(d), range(d, 0, -1))`. Relative to the box's top-left `(r, c)`, check the corner on each side: `lines[r][c + a]` (top), `lines[r + a][c + d]` (right), `lines[r + d][c + b]` (bottom), and `lines[r + b][c]` (left). `a = 0` gives the same squares as Part 1.
- Complexity: O(n⁴). About 33 million iterations, 1.4 s.

## What I learned

- Going around the corners, the step turns 90° each time: `(a, b)` → `(b, -a)` → `(-a, -b)` → `(-b, a)`. Thinking in integer steps instead of angles counts every square whose corners are on the grid.
- Running `a` from 0 through `d` counts squares twice, because `(0, d)` and `(d, 0)` are the same square. Stop at `d - 1`.
- A negative index in Python reads from the end without an error (`lines[-1]` is the last line). When I placed the corners at `±` offsets from the center, I got a wrong answer silently instead of an `IndexError`.
- I changed the loop variable from "cells per side" to "distance between corners" but left `range(n - d + 1)` as it was, and the off-by-one caused an `IndexError`. `range(n - d)` is correct.
- An undefined variable raises `NameError` only when that line runs. `ruff check` (F821) catches it before running.
- `all()` with a generator expression reads well but was about 5 times slower than chained `and` (0.29 s vs 0.05 s).
- `zip` can walk two ranges side by side.
