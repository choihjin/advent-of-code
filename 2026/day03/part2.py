# Advent of Code 2026 Day 3 Part 2
# https://adventofcode.com/2026/day/3
import sys


def solve(lines: list[str]) -> int:
    n = len(lines)
    ans = 0

    for d in range(1, n):
        for a, b in zip(range(d), range(d, 0, -1)):
            for r in range(n - d):
                for c in range(n - d):
                    if (
                        lines[r][c + a] == "#"
                        and lines[r + a][c + d] == "#"
                        and lines[r + b][c] == "#"
                        and lines[r + d][c + b] == "#"
                    ):
                        ans += 1

    return ans


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
