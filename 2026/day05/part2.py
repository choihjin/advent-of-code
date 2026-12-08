# Advent of Code 2026 Day 5 Part 2
# https://adventofcode.com/2026/day/5
import sys
from collections import deque


def compute(cur: int, op: str) -> int:
    res = str(cur)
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

    if len(res) > 4:
        return cur
    else:
        return int(res)


def solve(lines: list[str]) -> int:
    buttons = lines[0].split()

    seen = {0}
    dq = deque([0])

    while dq:
        cur = dq.popleft()

        for op in buttons:
            nxt = compute(cur, op)
            if nxt not in seen:
                dq.append(nxt)
                seen.add(nxt)

    return sum(seen)


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
