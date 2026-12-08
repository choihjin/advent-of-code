# Advent of Code 2026 Day 4 Part 1
# https://adventofcode.com/2026/day/4
import sys


def solve(barcode: str) -> int:
    for k in range(1, len(barcode) + 1):
        groups = [set() for _ in range(k)]
        for i, ch in enumerate(barcode):
            if ch != "?":
                if groups[i % k] and ch not in groups[i % k]:
                    break
                groups[i % k].add(ch)
        else:
            return k

    return 0


if __name__ == "__main__":
    lines = sys.stdin.read().splitlines()
    print(sum(solve(line) for line in lines))
