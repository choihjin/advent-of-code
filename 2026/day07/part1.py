# Advent of Code 2026 Day 7 Part 1
# https://adventofcode.com/2026/day/7
import sys


def solve(lines: list[str]) -> str:
    known = {}

    while "SHOVEL" not in known:
        for line in lines:
            words = line.split()
            name = words[0]
            if words[2] == "at":
                x, y = map(int, words[3].split(","))
                known[name] = (x, y)
            elif words[3] == "from":
                base = words[4]
                if base in known:
                    dx, dy = map(int, words[2].split(","))
                    x, y = known[base]
                    known[name] = (x + dx, y + dy)
            elif words[2] == "between":  # D is between E and B
                base1, base2 = words[3], words[5]
                if base1 in known and base2 in known:
                    x1, y1 = known[base1]
                    x2, y2 = known[base2]
                    known[name] = ((x1 + x2) // 2, (y1 + y2) // 2)

    x, y = known["SHOVEL"]
    return f"{x},{y}"


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
