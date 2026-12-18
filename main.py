"""Last Cookie Excuse: writes one funny excuse line to /output/entry.txt."""

import os
import sys

LINE = (
    "I ate the last cookie to save Santa the calories \u2014 "
    "the man has enough on his plate. Well, he did."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if "http" in line.lower() or "www." in line.lower():
        raise ValueError("entry must not contain links")
    if line != line.strip() or "  " in line:
        raise ValueError("entry must have clean spacing with no padding")
    if not line[0].isupper() or not line.endswith("."):
        raise ValueError("entry must read as one finished sentence")


def main() -> int:
    validate(LINE)
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local fallback when /output is not writable outside the grader.
        fallback = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
