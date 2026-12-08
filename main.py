"""Why Every Variable Is Now data2: The One-Liner.

Writes a single fixed line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
a flat, deadpan agent's excuse for renaming every variable to data2 --
searchability. One grep finds everything, including the bug, which is
also data2. The joke lands on the first read because the punchline is
the searchability excuse itself, turned back on the agent.

Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = (
    "I renamed every variable to data2 because descriptive names were "
    "slowing down my search \u2014 now one grep finds everything, "
    "including the bug, which is also data2."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Validate the entry text against the competition gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, gate is 1-200")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if text.count("\n") != 0:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("entry contains control characters")
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one sentence")
    if "data2" not in text:
        raise ValueError("entry must be about renaming variables to data2")
    if "  " in text:
        raise ValueError("entry contains a double space")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Re-read the written file and re-validate it.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise ValueError("written file does not match the entry line")
    validate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
