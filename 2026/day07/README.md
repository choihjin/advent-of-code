# 2026 Day 7

Problem: https://adventofcode.com/2026/day/7

<!-- Do not copy the puzzle text or input here (https://adventofcode.com/about) -->

## Part 1

- Approach: keep a dict `known` from name to coordinates and go through the lines again and again. A line is used only when every place it refers to is already in `known`; otherwise it waits for the next pass. Stop once `SHOVEL` is known. A topological sort would also work, but repeating the passes is simpler and needs only 10 of them on my input.
- Complexity: O(p × n) (n = lines, p = passes), O(n²) at worst. With n = 781 it runs in about 0.02 s.

## Part 2

- Approach: waiting for known places never reaches `X`, so treat every line as a linear equation and eliminate names one by one (Gaussian elimination). x and y are independent, so `locate` runs once per axis.
  1. `to_equation` turns a line into a dict of coefficients that add up to 0, with the constant under the key `"1"`. `C is -91,+60 from D` becomes `{"C": 1, "D": -1, "1": 91}` on the x axis. A "between" line is multiplied by 2 to avoid fractions.
  2. `substitute` replaces one name in an equation with its expression. Names already in `known` are replaced first.
  3. Pick one remaining name, rearrange to "name = the rest", substitute that into the earlier expressions, and store it in `known`.
  4. After the last line, the expression for `X` is only a constant, and that is the answer.
- Complexity: O(n² × t) (t = terms in one expression), since each new expression is checked against all the earlier ones. On my input t never goes above 22, and it runs in about 0.04 s.

## What I learned

- `x1 + x2 // 2` is `x1 + (x2 // 2)`. The midpoint needs parentheses: `(x1 + x2) // 2`.
- In Part 1 `known` holds numbers. In Part 2 it holds expressions, so a line can be used even when the place it refers to is still unknown.
- Moving a term across `=` flips its sign: `P = 10` is `{"P": 1, "1": -10}`. Plugging values solved by hand into each equation and checking that the sum is 0 catches sign mistakes quickly.
- Some names are defined on more than one line, so the first name on a line may already have been substituted away. Pick from the names left in the equation instead.
- A dict passed to a function is the same object, like a C++ reference. `substitute` changes `eq` in place and returns nothing.
- `value` in `for key, value in eq.items()` is not a reference like `auto&`. Assign to `eq[key]` to change the dict.
- Adding or deleting keys while looping over a dict raises `RuntimeError`. Loop over a copy of the keys, `list(eq)`. Changing the value of an existing key is fine.
- `eq.get(key, 0)` returns 0 for a missing key without inserting it. C++ `map[key]` inserts it.
- `/` always gives a float, so the result is rounded at the end. On my input it matches the exact result from `fractions.Fraction`.
