# Advent of Code

[Advent of Code](https://adventofcode.com/) 풀이를 연도별로 모아 둔 저장소입니다. 그동안 주로 C++를 써 왔고, Python에 익숙해지려고 여기서는 Python으로만 풉니다.

## 2026

| Day | 문제 | Part 1 | Part 2 | 풀이 |
|----:|------|:------:|:------:|------|
| 1 | [Dusty Shed](https://adventofcode.com/2026/day/1) | ⭐ | ⭐ | [day01](2026/day01/) |
| 2 | [Fulminating Farmland](https://adventofcode.com/2026/day/2) | ⭐ | ⭐ | [day02](2026/day02/) |
| 3 | [Foggy Forest](https://adventofcode.com/2026/day/3) | ⭐ | ⭐ | [day03](2026/day03/) |
| 4 | [Perilous Pier](https://adventofcode.com/2026/day/4) | ⭐ | ⭐ | [day04](2026/day04/) |
| 5 | [Rhythmic Factory](https://adventofcode.com/2026/day/5) | ⭐ | ⭐ | [day05](2026/day05/) |
| 6 | [Obscured Airfield](https://adventofcode.com/2026/day/6) | ⭐ | ⭐ | [day06](2026/day06/) |
| 7 | [Lava Flows](https://adventofcode.com/2026/day/7) | ⭐ | ⭐ | [day07](2026/day07/) |

## 실행 방법

bash, curl, Python 3.10 이상이 필요합니다.

처음 한 번은 `.env`를 만들어 AoC 세션 쿠키를 넣습니다. 개인 입력과 Part 2 본문은 로그인해야 받을 수 있어서 쿠키가 필요합니다. 쿠키 값을 찾는 방법은 `.env.example`에 적어 두었습니다.

```sh
cp .env.example .env
```

그 뒤로는 퍼즐이 열릴 때마다(한국 시간 14:00) 이렇게 씁니다.

```sh
./aoc new 2026 3              # 2026/day03/ 생성, 문제는 puzzle.md, 개인 입력은 input.txt로 저장
./aoc run 2026 3 1 example    # Part 1을 예제로 실행 (예제는 example.txt에 붙여넣기)
./aoc run 2026 3 1            # Part 1을 개인 입력으로 실행
./aoc fetch 2026 3            # Part 1을 맞힌 뒤 Part 2 본문을 puzzle.md에 받기
./aoc run 2026 3              # Part 1, 2 모두 실행
```

Part 2 예제가 Part 1과 다르면 `example2.txt`를 만들고 `./aoc run 2026 3 2 example2`로 돌립니다. 다른 Python으로 실행하려면 명령 앞에 `PYTHON=python3.14`를 붙입니다.

## 폴더 구조

```
2026/day01/
├── part1.py      Part 1 풀이
├── part2.py      Part 2 풀이
├── README.md     접근 방법과 복잡도 메모
├── puzzle.md     문제 본문 (커밋 안 함)
├── input.txt     개인 퍼즐 입력 (커밋 안 함)
└── example.txt   문제 예제 (커밋 안 함)
template/         ./aoc new가 복사하는 파일
tools/            문제 페이지를 Markdown으로 바꾸는 스크립트
```

AoC 제작자가 [퍼즐 원문과 입력을 저장소에 올리지 말아 달라고 요청](https://adventofcode.com/about)해서 `puzzle*.md`(번역 포함), `input*.txt`, `example*.txt`는 `.gitignore`로 뺐습니다.
