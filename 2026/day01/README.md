# 2026 Day 1

문제: https://adventofcode.com/2026/day/1

<!-- 문제 원문과 퍼즐 입력은 옮겨 적지 않는다 (https://adventofcode.com/about) -->

## Part 1

- 접근: 각 줄의 ID를 정수로 바꿔 `Counter`로 등장 횟수를 세고, `most_common(3)`으로 가장 많이 나온 3개를 골라 `math.prod`로 곱했다.
- 복잡도: 세기 O(n), 상위 3개 고르기 O(k) (n = 줄 수, k = 서로 다른 ID 수). `most_common(3)`은 내부적으로 `heapq.nlargest`를 써서 전체를 정렬하지 않는다.

## Part 2

- 접근: `most_common()`을 인자 없이 부르면 전체가 많이 나온 순서로 정렬된다. 끝의 3개(`[-3:]`)가 가장 적게 나온 ID다.
- 복잡도: O(n + k log k). 전체를 정렬하지만 k = 500이라 차이가 없다. 정렬 없이 하려면 `heapq.nsmallest`.

## 배운 점

- `splitlines()`로 읽은 줄은 문자열이다. 정수로 안 바꾸고 `prod`에 넣으면 `TypeError: can't multiply sequence by non-int of type 'str'`.
- `map`은 한 번 끝까지 읽으면 비는 이터레이터다. 매개변수에 덮어쓰지 말고 `Counter(map(int, lines))`처럼 바로 넘기거나, 여러 번 쓸 거면 `list()`로 만든다.
- `most_common`은 개수가 같으면 먼저 나온 원소를 앞에 둔다. 경계에 동점이 있으면 답이 입력 순서에 따라 달라질 수 있다. 이 입력은 동점이 없었다.
- 튜플 언패킹(`for id_, _ in top3`)과 제너레이터식(`prod(id_ for ...)`).
