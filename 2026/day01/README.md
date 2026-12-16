# 2026 Day 1

Problem: https://adventofcode.com/2026/day/1

<!-- Do not copy the puzzle text or input here (https://adventofcode.com/about) -->

## Part 1

- Approach: convert the ID on each line to an integer, count occurrences with `Counter`, take the 3 most common with `most_common(3)`, and multiply them with `math.prod`.
- Complexity: O(n) to count and O(k) to pick the top 3 (n = lines, k = distinct IDs). `most_common(3)` uses `heapq.nlargest` internally, so it does not sort everything.

## Part 2

- Approach: `most_common()` without an argument returns everything sorted from most to least common. The last 3 (`[-3:]`) are the least common IDs.
- Complexity: O(n + k log k). It sorts everything, but k = 500 so it makes no difference. `heapq.nsmallest` would avoid the sort.

## What I learned

- Lines from `splitlines()` are strings. Passing them to `prod` without converting gives `TypeError: can't multiply sequence by non-int of type 'str'`.
- `map` returns an iterator that is empty after one full read. Don't overwrite the parameter with it; pass it directly as in `Counter(map(int, lines))`, or make a `list()` if it is needed more than once.
- `most_common` puts the element seen first ahead when counts are equal. With a tie at the cutoff, the answer could depend on the input order. This input had no such tie.
- Tuple unpacking (`for id_, _ in top3`) and generator expressions (`prod(id_ for ...)`).
