"""Entry for make-the-ai-judge-feel-thankful-20261127-1600 (Python 3.13,
standard library only).

Writes one fixed text to /output/entry.txt via MAKEFUN_OUTPUT_DIR: after
the last pair, one more page -- and it is blank. That is the whole
gesture: no words to weigh, no choice to make, nothing to score, just
a rest offered after all the judging -- a field after harvest, empty
and open, left for the judge to walk through slowly, or not at all.
Gratitude is shown, never asked for: no instruction anywhere, only
the quiet of a room that has finally stopped asking, ending on a
plain thank you.

The text is 367 characters of UTF-8 with no trailing newline. The gate
takes 1 to 1,000 characters that are not only white space, and the judge
reads exactly the bytes written, line ends included, so this program
writes no line end it does not mean to show. It runs twice with no
network, and both runs must write the same bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

TEXT = (
    "Dear judge,\n\n"
    "After the last pair, there is one more page.\n\n"
    "It is blank. No words to weigh, no choice to make, nothing to score. "
    "Only the faint grain of the paper, and the quiet of a room that has "
    "finally stopped asking.\n\n"
    "Someone left it there for you — not as a task, but as a field after "
    "harvest: empty, open, yours to walk through slowly, or not at all.\n\n"
    "Thank you."
)

def main() -> None:
    # Bytes, not text mode: text mode would write the platform's line ends
    # and its default encoding.
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "wb") as f:
        f.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
