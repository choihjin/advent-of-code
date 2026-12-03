# Advent of Code 2026 Day 3 Part 1
# https://adventofcode.com/2026/day/3
import sys


def solve(lines: list[str]) -> int:
    n = len(lines)
    ans = 0

    for d in range(1, n):
        for r in range(n - d):
            for c in range(n - d):
                if (
                    lines[r][c] == "#"
                    and lines[r + d][c] == "#"
                    and lines[r][c + d] == "#"
                    and lines[r + d][c + d] == "#"
                ):
                    ans += 1

    return ans


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
