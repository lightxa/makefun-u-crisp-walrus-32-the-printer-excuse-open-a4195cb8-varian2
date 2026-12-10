"""Printer excuse entry: writes one excuse line to /output/entry.txt.

Pure stdlib, deterministic, no network. The line is assembled from
spoken chunks instead of pasted as one literal.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 160

# The excuse, kept as separate spoken chunks.
EXCUSE_PARTS = (
    "My printer printed",
    "all 47 pages of my thesis",
    "without a hiccup,",
    "then kept the final page",
    "for itself as a souvenir.",
)


def join_parts(parts):
    """Join spoken chunks with single spaces into one line."""
    return " ".join(chunk.strip() for chunk in parts)


def check_gate(line):
    """Validate the line against the kit gate before writing."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty text with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 160 characters")
    return line


def build_entry():
    """Assemble the excuse line from its parts."""
    return join_parts(EXCUSE_PARTS)


def main():
    line = check_gate(build_entry())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
