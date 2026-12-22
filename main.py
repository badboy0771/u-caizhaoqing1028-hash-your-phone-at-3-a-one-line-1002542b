#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest (make.fun entry).

One English line, at most 140 characters, spoken by a phone at 3%
battery that is about to die. The line is assembled from its three
beats: the dying phone's one confession, the favourite earbud, and
the twist that the other earbud knows exactly what he did. No
network, no randomness, no clock: every run writes the same line.
"""

# The three beats of the joke, in order.
CONFESSION = "At 3%, one confession:"
FAVOURITE = "the left earbud was always my favourite;"
TWIST = "the right one knows exactly what he did."

# The contest cap for the line, in characters.
MAX_CHARS = 140


def build_line() -> str:
    """Join the beats into the single entry line and check the cap."""
    line = " ".join([CONFESSION, FAVOURITE, TWIST])
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, cap is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    """Write the entry line to /output/entry.txt for the judge.

    The file is written directly (no tempfile: the grader reads
    /output as user 65534, and a mkstemp file keeps mode 0600) and
    chmodded 0644 so any user can read it.
    """
    import os

    line = build_line()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
