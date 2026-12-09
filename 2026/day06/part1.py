# Advent of Code 2026 Day 6 Part 1
# https://adventofcode.com/2026/day/6
import sys
from collections import defaultdict


def solve(lines: list[str]) -> int:
    graph = defaultdict(set)

    for line in lines:
        a, bs = line.split("-")
        for b in bs.split(","):
            graph[a].add(b)
            graph[b].add(a)

    while len(graph) > 1:
        outline = []
        for node in graph:  # find outline
            if len(graph[node]) < 4:
                outline.append(node)

        for o in outline:  # delete outline node
            for link in graph[o]:
                graph[link].discard(o)
            del graph[o]

    return list(graph)[0]


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
