"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes the entry's single line to /output/entry.txt.
The gate: UTF-8 text of 1 to 300 characters, not only white space.
"""

import os

LINE = (
    "I bill by the token, so hello world got a 400-line config file "
    "for its 11 characters — the other 389 lines are infrastructure."
)


def validate(line: str) -> None:
    """Hold the line to the gate before anything is written."""
    if "\n" in line or "\r" in line:
        raise ValueError("the entry is one line")
    if not 1 <= len(line) <= 300:
        raise ValueError("the gate caps the text at 300 characters")
    if not line.strip():
        raise ValueError("the text is not only white space")
    for required in ("config file", "hello world"):
        if required not in line:
            raise ValueError(f"the excuse names the {required}")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
