"""AoC 퍼즐 페이지 HTML(stdin)에서 문제 본문만 뽑아 Markdown으로 출력한다.

사용: python3 tools/puzzle_md.py <year> <day> < page.html > puzzle.md
"""

import re
import sys
from html.parser import HTMLParser

BASE = "https://adventofcode.com"
# 문제 본문(article)과, 로그인 상태면 나오는 "Your puzzle answer was ..." 문단
CHUNK = re.compile(
    r'<article class="day-desc">.*?</article>|<p>Your puzzle answer was.*?</p>',
    re.DOTALL,
)


class ToMarkdown(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.out: list[str] = []
        self.in_pre = False
        self.in_code = False
        self.hrefs: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "pre":
            self.in_pre = True
            self.out.append("```\n")
        elif tag == "code" and not self.in_pre:
            self.in_code = True
            self.out.append("`")
        elif tag == "em" and not (self.in_pre or self.in_code):
            self.out.append("**")
        elif tag == "h2":
            self.out.append("## ")
        elif tag == "li":
            self.out.append("- ")
        elif tag == "a":
            href = dict(attrs).get("href") or ""
            self.hrefs.append(BASE + href if href.startswith("/") else href)
            self.out.append("[")

    def handle_endtag(self, tag):
        if tag == "pre":
            self.in_pre = False
            if not self.out[-1].endswith("\n"):
                self.out.append("\n")
            self.out.append("```\n\n")
        elif tag == "code" and not self.in_pre:
            self.in_code = False
            self.out.append("`")
        elif tag == "em" and not (self.in_pre or self.in_code):
            self.out.append("**")
        elif tag in ("h2", "p", "ul"):
            self.out.append("\n\n")
        elif tag == "li":
            self.out.append("\n")
        elif tag == "a" and self.hrefs:
            self.out.append(f"]({self.hrefs.pop()})")

    def handle_data(self, data):
        # <pre> 안은 그대로 두고, 블록 태그 사이의 줄바꿈만 있는 텍스트는 버린다.
        if self.in_pre or not (data.isspace() and "\n" in data):
            self.out.append(data)


def main() -> None:
    year, day = sys.argv[1], sys.argv[2]
    chunks = CHUNK.findall(sys.stdin.read())
    if not chunks:
        sys.exit("문제 본문을 찾지 못했습니다")

    parser = ToMarkdown()
    for chunk in chunks:
        parser.feed(chunk)
    body = "".join(parser.out)
    body = re.sub(r"^## --- (.*?) ---$", r"## \1", body, flags=re.MULTILINE)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()

    print(f"# Advent of Code {year} Day {day}\n\n{BASE}/{year}/day/{day}\n\n{body}")


if __name__ == "__main__":
    main()
