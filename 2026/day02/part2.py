# Advent of Code 2026 Day 2 Part 2
# https://adventofcode.com/2026/day/2
import sys
from collections import Counter


def solve(lines: list[str]) -> int:
    counts = Counter(lines[0])
    colors = "roygbv"

    cur = 0
    ans = 0

    for _ in lines[0]:
        for dist in range(6, 0, -1):
            nxt = (cur + dist) % 6
            color = colors[nxt]

            if counts[color]:
                counts[color] -= 1
                ans += dist
                cur = nxt
                break

    return ans


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
