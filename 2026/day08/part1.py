# Advent of Code 2026 Day 8 Part 1
# https://adventofcode.com/2026/day/8
import sys


def solve(lines: list[str]) -> str:
    seed = lines[0].split()[1]
    start = int(lines[1].split()[2])
    length = int(lines[2].split()[2])

    passwd = seed
    i = 1
    while True:
        if len(passwd) >= start + length:
            break
        passwd += passwd[i - 1 : i - 1 + i][::-1]
        i += 1

    return passwd[start - 1 : start - 1 + length]


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
