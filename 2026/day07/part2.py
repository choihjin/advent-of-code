# Advent of Code 2026 Day 7 Part 2
# https://adventofcode.com/2026/day/7
import sys


def to_equation(line, axis):
    words = line.split()
    name = words[0]
    if words[2] == "at":
        value = int(words[3].split(",")[axis])
        return {name: 1, "1": -value}
    if words[3] == "from":
        value = int(words[2].split(",")[axis])
        return {name: 1, words[4]: -1, "1": -value}
    return {name: 2, words[3]: -1, words[5]: -1}


def substitute(eq, name, expr):
    """Replace name in eq with expr, in place."""
    c = eq.pop(name)
    for key, value in expr.items():
        eq[key] = eq.get(key, 0) + c * value
    for key in list(eq):
        if eq[key] == 0:
            del eq[key]


def locate(lines, axis, target):
    """Return one coordinate of target (axis 0 is x, 1 is y)."""
    known = {}
    for line in lines:
        eq = to_equation(line, axis)

        # 1. substitute known names
        for key in list(eq):
            if key in known:
                substitute(eq, key, known[key])

        # 2. pick a remaining name; none left means nothing new
        names = [key for key in eq if key != "1"]
        if not names:
            continue
        name = names[0]

        # 3. rearrange to "name = the rest"
        c = eq.pop(name)
        for key in eq:
            eq[key] = -eq[key] / c

        # 4. update earlier expressions, then store this one
        for old in known.values():
            if name in old:
                substitute(old, name, eq)
        known[name] = eq

    return round(known[target].get("1", 0))


def solve(lines: list[str]) -> str:
    x = locate(lines, 0, "X")
    y = locate(lines, 1, "X")
    return f"{x},{y}"


if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
