# Advent of Code 2026 Day 2 Part 1
# https://adventofcode.com/2026/day/2
import sys


def solve(lines: list[str]) -> int:
    colors = "roygbv"

    cur = 0
    dist = 0
    for nxt in map(colors.index, lines[0]):
        dist += (nxt - cur) % 6 or 6
        cur = nxt

    return dist


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
