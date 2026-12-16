# Advent of Code 2026 Day 6 Part 2
# https://adventofcode.com/2026/day/6
import sys
from collections import defaultdict

ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
EXAMPLE_ANCHORS = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}


def find(grid, target):
    for y, row in enumerate(grid):
        for x, node in enumerate(row):
            if node == target:
                return x, y


def fits(grid, anchors):
    return all(locate(grid, light, anchors) == anchors[light] for light in anchors)


def flip(grid):
    return [row[::-1] for row in grid]


def rotate(grid):
    return [column[::-1] for column in zip(*grid)]


def locate(grid, target, anchors):
    x, y = find(grid, "1")
    goal_x, goal_y = anchors["1"]
    dx = goal_x - x
    dy = goal_y - y

    x, y = find(grid, target)
    return x + dx, y + dy


def solve(lines: list[str]) -> str:
    graph = defaultdict(set)

    for line in lines:
        a, bs = line.split("-")
        for b in bs.split(","):
            graph[a].add(b)
            graph[b].add(a)

    if "2026" in graph:
        anchors, target = ANCHORS, "2026"
    else:
        anchors, target = EXAMPLE_ANCHORS, "7"

    used = set()
    first_row = []
    for node in graph:
        if len(graph[node]) == 2:
            used.add(node)
            first_row.append(node)
            break
    while True:
        for node in graph[first_row[-1]]:
            if node not in used and len(graph[node]) < 4:
                used.add(node)
                first_row.append(node)
                break
        if len(graph[first_row[-1]]) == 2:
            break

    grid = [first_row]
    while len(grid) != len(first_row):
        new_row = []
        for node in grid[-1]:
            (below,) = graph[node] - used
            new_row.append(below)
            used.add(below)
        grid.append(new_row)

    for _ in range(2):
        for _ in range(4):
            if fits(grid, anchors):
                x, y = locate(grid, target, anchors)
                return f"{x},{y}"
            grid = rotate(grid)
        grid = flip(grid)

    raise ValueError("no matching orientation")


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
