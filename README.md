# Advent of Code

My [Advent of Code](https://adventofcode.com/) solutions, organized by year.

## 2026

| Day | Puzzle | Part 1 | Part 2 | Notes |
|----:|------|:------:|:------:|------|
| 1 | [Dusty Shed](https://adventofcode.com/2026/day/1) | ⭐ | ⭐ | [day01](2026/day01/) |
| 2 | [Fulminating Farmland](https://adventofcode.com/2026/day/2) | ⭐ | ⭐ | [day02](2026/day02/) |
| 3 | [Foggy Forest](https://adventofcode.com/2026/day/3) | ⭐ | ⭐ | [day03](2026/day03/) |
| 4 | [Perilous Pier](https://adventofcode.com/2026/day/4) | ⭐ | ⭐ | [day04](2026/day04/) |
| 5 | [Rhythmic Factory](https://adventofcode.com/2026/day/5) | ⭐ | ⭐ | [day05](2026/day05/) |
| 6 | [Obscured Airfield](https://adventofcode.com/2026/day/6) | ⭐ | ⭐ | [day06](2026/day06/) |
| 7 | [Lava Flows](https://adventofcode.com/2026/day/7) | ⭐ | ⭐ | [day07](2026/day07/) |
| 8 | [Word Pass](https://adventofcode.com/2026/day/8) | ⭐ | | [day08](2026/day08/) |

## Usage

Requires bash, curl, and Python 3.10 or later.

The first time, create `.env` and put your AoC session cookie in it. The cookie is needed because your personal input and the Part 2 text are only available when logged in. `.env.example` explains how to find the value.

```sh
cp .env.example .env
```

After that, run these whenever a puzzle unlocks (14:00 KST).

```sh
./aoc new 2026 3              # create 2026/day03/, save the puzzle as puzzle.md and your input as input.txt
./aoc run 2026 3 1 example    # run Part 1 on the example (paste the example into example.txt)
./aoc run 2026 3 1            # run Part 1 on your input
./aoc fetch 2026 3            # after solving Part 1, download the Part 2 text into puzzle.md
./aoc run 2026 3              # run both Part 1 and Part 2
```

If Part 2 has a different example from Part 1, create `example2.txt` and run `./aoc run 2026 3 2 example2`. To use another Python, put `PYTHON=python3.14` before the command.

## Layout

```
2026/day01/
├── part1.py      Part 1 solution
├── part2.py      Part 2 solution
├── README.md     notes on approach and complexity
├── puzzle.md     puzzle text (not committed)
├── input.txt     personal puzzle input (not committed)
└── example.txt   puzzle example (not committed)
template/         files copied by ./aoc new
tools/            script that converts the puzzle page to Markdown
```

The creator of AoC [asks people not to publish puzzle text or inputs](https://adventofcode.com/about), so `puzzle*.md` (including translations), `input*.txt`, and `example*.txt` are excluded in `.gitignore`.
