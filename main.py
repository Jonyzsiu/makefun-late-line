#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one short line, the funniest excuse for being late to work,
to /output/entry.txt.

The line (74 characters, inside the 1-140 gate):
    Sorry I'm late — I got stuck behind a hearse and it felt rude to overtake.

Why this line: it is a straight-faced excuse a boss might actually hear,
not a general workplace joke. The twist lands inside the line itself —
politeness towards a funeral procession as the reason for being late —
and it stays clear of the stock material (traffic, alarm, car trouble).
Short, punchy, and easy to get in one read.

Deterministic: no randomness, no clock, no network, no environment input.
The same bytes come out on every run.
"""

import os
import sys

LINE = "Sorry I'm late \u2014 I got stuck behind a hearse and it felt rude to overtake."

MAX_LEN = 140


def validate_line(text):
    """Check the line against the competition gate.

    Gate: UTF-8 text, 1 to 140 characters, not only white space, one line.
    Returns a list of problems (empty means valid).
    """
    problems = []
    if not isinstance(text, str):
        problems.append("line must be text")
        return problems
    if not text.strip():
        problems.append("line is empty or only white space")
    if not 1 <= len(text) <= MAX_LEN:
        problems.append(
            "line is %d characters, outside the 1-%d gate" % (len(text), MAX_LEN)
        )
    if "\n" in text or "\r" in text:
        problems.append("line spans more than one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("line is not valid UTF-8 text: %s" % exc)
    return problems


def validate_content(text):
    """Check the line against the judge's brief, not just the gate.

    Brief: a one-line excuse for being late to work — on subject, with
    the twist inside the line itself, fresh rather than a stock excuse,
    short and punchy, straight-faced enough for a boss to hear.
    Returns a list of problems (empty means valid).
    """
    problems = []
    lowered = text.lower()
    if "late" not in lowered:
        problems.append("line never says it is about being late")
    if not lowered.startswith("sorry i'm late"):
        problems.append("line does not open as an excuse for being late")
    if "hearse" not in lowered or "overtake" not in lowered:
        problems.append("line lost its twist (the hearse it felt rude to overtake)")
    for stock in ("traffic", "alarm", "overslept", "car broke down",
                  "car wouldn't start", "dog ate"):
        if stock in lowered:
            problems.append("line leans on the stock excuse %r" % stock)
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("line must be exactly one sentence ending in a period")
    if not 5 <= len(text.split()) <= 30:
        problems.append("line is %d words, outside the 5-30 punchy range"
                        % len(text.split()))
    return problems


def main():
    problems = validate_line(LINE) + validate_content(LINE)
    if problems:
        for problem in problems:
            print("invalid: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
