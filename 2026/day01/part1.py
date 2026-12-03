# Advent of Code 2026 Day 1 Part 1
# https://adventofcode.com/2026/day/1
import sys
from collections import Counter
from math import prod


def solve(lines: list[str]) -> int:
    top3 = Counter(map(int, lines)).most_common(3)
    answer = prod(id_ for id_, _ in top3)

    return answer


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
