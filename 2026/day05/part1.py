# Advent of Code 2026 Day 5 Part 1
# https://adventofcode.com/2026/day/5
import sys
from itertools import product


def compute(exp: list[str]) -> int:
    res = "0"

    for op in exp:
        op = op[1:-1]

        if op.isdigit():
            res = str(int(res + op))
        elif op.startswith("*"):
            res = str(int(res) * int(op[1:]))
        elif op.startswith("/"):
            res = str(int(res) // int(op[1:]))
        elif "->" in op:
            a, b = op.split("->")
            res = res.replace(a, b)
        elif op == "oct":
            res = oct(int(res))[2:]
        elif op == "bksp":
            res = res[:-1] or "0"

    return int(res)


def solve(lines: list[str]) -> int:
    buttons = lines[0].split()
    ans = set()

    for i in range(4):
        for exp in product(buttons, repeat=i):
            ans.add(compute(exp))

    return sum(ans)


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
