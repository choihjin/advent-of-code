# 2026 Day 2

Problem: https://adventofcode.com/2026/day/2

<!-- Do not copy the puzzle text or input here (https://adventofcode.com/about) -->

## Part 1

- Approach: map the colors `roygbv` to the numbers 0 to 5 (`map(colors.index, lines[0])`) and compute the distance from the current position `cur` to the next color `nxt` as `(nxt - cur) % 6 or 6`. The same color gives remainder 0, which becomes 6. After adding the distance, move with `cur = nxt`.
- Complexity: O(n) (n = program length).

## Part 2

- Approach: greedy, exactly as the puzzle describes. Count how many of each color are left with `Counter(lines[0])`. At each step try distances from 6 down to 1 and use the first color `(cur + dist) % 6` that is still available.
- Complexity: O(6n).

## What I learned

- In Python, `%` with a positive divisor is never negative, because the quotient is rounded down (floor). `-1 % 6 == 5`, while C++ gives `-1`. Distances around a circle don't need a `+ 6` correction.
- `x % 6 or 6`: `or` returns the second value when the first one is falsy (0). `(x - 1) % 6 + 1` does the same thing.
- Forgetting to update the current position (`cur`) in the loop measures every distance from the starting point. This was the bug in my first attempt at Part 1.
- `Counter(lines)` counts each whole line as one element. To count characters, pass the string: `Counter(lines[0])`. This was the bug in my first attempt at Part 2.
- `enumerate`, dict comprehensions, and passing a method (`colors.index`) to `map`.
