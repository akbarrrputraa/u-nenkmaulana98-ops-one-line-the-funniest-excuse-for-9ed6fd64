"""One Line: The Funniest Excuse for Being Late — make.fun bounty entry.

Writes a single line, 1-200 characters, to /output/entry.txt: one funny,
specific, deadpan excuse for being late, and nothing else.

Stdlib only. Fully deterministic: the same line is written on every run.
"""

import os

# Revised: a duck crossing is a real reason to stop; "confirm" makes the
# last duck sound bureaucratic, so the hierarchy punchline lands deadpan
# on the final word. Short, specific, one joke, understood in two seconds.
LINE = (
    "Sorry I'm late — a family of ducks crossed in front of me, and the "
    "last one stopped to confirm I understood the hierarchy."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
