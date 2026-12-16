# 2026 Day 4

Problem: https://adventofcode.com/2026/day/4

<!-- Do not copy the puzzle text or input here (https://adventofcode.com/about) -->

## Part 1

- Approach: with `k` commands, position `i` is printed in the color of command `i % k`. So group the positions by `i % k`; if every group has only one color, ignoring `?`, then `k` commands are enough. Increase `k` from 1, and the first one that works is the answer for that barcode. The groups are `[set() for _ in range(k)]`, and a different color arriving in a group that already has one triggers a `break`. `for ... else` returns the `k` that gets through without a `break`, and `sum(solve(line) for line in lines)` adds up the lines.
- Complexity: O(L²) per barcode (L = barcode length). L is 2 to 8 in the input, so it runs in under 0.1 s.

## Part 2

- Approach: the whole input is one barcode. Join the lines without newlines using `"".join(lines)`, then run the same loop as Part 1.
- Complexity: O(N²) at worst (N = 20,000). Each failing `k` hit a conflict right after position `k`: the number of characters read was 1.02 times the number of sets created. So the real work is about A²/2 for an answer of A, and it runs in 0.25 s.

## What I learned

- `set` is a built-in type (C++ `unordered_set`). Use `add`, `in`, and `len`; it can't be indexed like `s[x]` (`TypeError: 'set' object is not subscriptable`). An empty set is `set()`; `{}` is an empty dict.
- `[set()] * k` refers to the same set `k` times. For separate sets, use `[set() for _ in range(k)]`.
- A non-empty set is truthy. Write `if s` instead of `len(s) > 0`.
- A conflict is a different color arriving in a group that already has one color. I first wrote `len(...) > 1`, which caught the conflict one step late.
- `==` and `!=` run without an error even when the types differ. I compared a set with `'?'`, which was always `True`, so `?` kept going into the sets. In C++ this would be a compile error.
- `break` leaves only the innermost loop. After finding a working `k` I only did `ans += k`, so the outer `for k` kept running and added every `k` that works. Moving the work for one barcode into a function and using `return` fixed it.
- `for ... else`: `else` runs only when the loop ends without a `break`. It replaces checking for the last index or a C++ `bool found` flag.
- `"separator".join(list)` joins strings. `strip()` only trims both ends and leaves the newlines in the middle.
- Another way: the slice `s[j::k]` is exactly group `j`. Checking that `set(s[j::k]) - {"?"}` has at most 1 element avoids building the groups one by one.
