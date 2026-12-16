# 2026 Day 6

Problem: https://adventofcode.com/2026/day/6

<!-- Do not copy the puzzle text or input here (https://adventofcode.com/about) -->

## Part 1

- Approach: peel off the outer layer again and again. An inner light has 4 neighbors, while edge and corner lights have fewer. Collecting every light with fewer than 4 neighbors and deleting them together lowers the neighbor counts of the next layer, which becomes the new edge. Repeat until one light is left; that is the center.
- Complexity: O(n³) (n = lights per side). There are n/2 layers, and each one scans all the remaining lights. The input has n = 41 and runs in about 0.02 s.

## Part 2

- Approach: lay the grid out, then find the orientation that matches the given coordinates.
  1. Lay out: start from a corner, which has 2 neighbors, and follow only lights with fewer than 4 neighbors to get the first row. Once the row above is fully used, each of its lights has exactly one unused neighbor, and that is the cell right below. Fill `grid` this way, one row at a time.
  2. Orient: `grid` may be rotated or flipped. Shift it so that light 1 is in place and check with `fits` that 2 and 3 match too. Try 4 rotations of 90 degrees, flip, and try 4 more, 8 in total. In the matching orientation, shift light 2026 by the same amount to get the answer.
- Complexity: O(V) (V = lights = n²). Each light is visited once while filling the rows, and there are only 8 orientations. The input has V = 1,681 and runs in about 0.02 s.

## What I learned

- Deleting lights is fine in Part 1 but not in Part 2. It changes the neighbor counts, so edges look like corners, and it removes the links needed to find the cell below. Keep `graph` unchanged and record used lights in a separate set, `used`.
- `len(node)` is the number of characters in the ID string. The neighbor count is `len(graph[node])`. The mistake gives no error, just a wrong result.
- A `for` variable survives after the loop. I deleted `for node in ...` by mistake, and the `node` from an earlier loop was used, giving a confusing `ValueError` instead of a `NameError`. In C++ this would be a compile error.
- Python has no `do-while`. To run once before deciding whether to stop, `break` inside `while True:`.
- `zip(*grid)` yields the columns one by one. Reading each column backwards (`[::-1]`) rotates 90 degrees clockwise; reading each row backwards flips left to right.
- `(below,) = graph[node] - used`: subtract one set from another and unpack only if exactly one element is left. Otherwise it raises `ValueError`, so it also checks the assumption that there is one unused neighbor.
- `enumerate(row)` gives the index and the value together. No need to loop over `range(len(row))`.
- A function that never reaches `return` returns `None`. `cannot unpack non-iterable NoneType` from `x, y = find(...)` means nothing was found.
- `raise ValueError("...")` is the C++ `throw`. Returning 0 with `return 0` when nothing is found would look like an answer, so raise an error instead.
- The order of strings in a set can differ between runs. The orientation of `grid` differed too, but the answer is the same because all 8 are tried.
