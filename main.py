#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — one line of comedy about Wi-Fi passwords.

The joke: the household treats the Wi-Fi password like a state secret
and then tapes it under the router, right next to the spare house key
— security theatre so thorough it helps the burglar twice.

This script exists only to carry that line to the grader. It checks
the text against the bounty's own gate (1 to 140 characters, not only
whitespace, a single line) and writes it to entry.txt in the directory
the grader provides.
"""

import os
import sys

# The bounty caps the line at 140 characters.
MAX_CHARS = 140

LINE = (
    "Our Wi-Fi password is taped under the router, next to the spare key "
    "\u2014 in case any hacker struggles to find the front door."
)

OUTPUT_FILE = "entry.txt"


def output_directory():
    """The grader's output dir, or /output when nothing is set."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_line():
    """Fail loudly if the line breaks the bounty's gate.

    It must be non-blank, fit inside the character cap, be a single
    line, and stay on brief: the punchline has to turn on the Wi-Fi
    password itself, so the line must name it.
    """
    text = LINE.strip()
    if not text:
        sys.exit("error: line is empty")
    if len(text) > MAX_CHARS:
        sys.exit(
            f"error: line is {len(text)} chars, over the "
            f"{MAX_CHARS}-char cap"
        )
    if "\n" in LINE or "\r" in LINE:
        sys.exit("error: line must be a single line")
    if "Wi-Fi" not in text:
        sys.exit("error: line must be about the Wi-Fi password")


def save_line(directory):
    """Write the line, with a trailing newline, to entry.txt.

    Then read the file back and confirm it holds exactly the line:
    a write that silently truncated or mangled the punchline must
    fail here, not in front of the grader.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != LINE + "\n":
        sys.exit("error: entry.txt does not hold the line as written")
    return path


def main():
    check_line()
    path = save_line(output_directory())
    print(f"wrote {len(LINE)}-char Wi-Fi punchline to {path}")


if __name__ == "__main__":
    main()
