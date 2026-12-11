#!/usr/bin/env python3
"""One-line excuse entry for make.fun.

Three candidates were considered in this session:

1. The env-var confession: paired receipt numbers (47 green here,
   0 in prod), an exact hour, an undocumented MAGIC flag, a named
   double-clicker, and a CEO watching -- closed with a verdict.
2. A timezone confession: my laptop still on Tuesday in UTC+7 while
   the demo laptop had rolled to Wednesday, and Priya double-clicked
   Checkout at 11:58 p.m. in front of finance. Specific, but the
   timezone twist needs a second read to land.
3. A warmed-cache confession: 19 minutes warming the cache, test
   user #1 who never logs out, rehearsing the one click that does
   not crash -- then the client clicked the other one at 9:01.
   Funny, but it stacks three setups before the punchline.

Candidate 1 wins: it lands in one read, names the exact thing that
differed, the exact hour, and the exact person watching, and the
verdict turns the excuse into the confession every developer has
actually made after a green local run.
"""

import os

LINE = (
    "It works on my machine: 47 green here, 0 in prod at 2:47 a.m. "
    "-- my .env has undocumented MAGIC=1 since March, and Dana "
    "double-clicked Pay on the CEO's screen-share. "
    "Verdict: ship my laptop."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
