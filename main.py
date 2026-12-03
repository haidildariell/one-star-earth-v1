"""One-Star Earth: An Alien's Verdict.

Writes the winning one-star review text to /output/entry.txt.
Pure Python 3.13 standard library, no external reads, no network.
"""

import os

ENTRY_TEXT = (
    "The famous viewpoint was a fenced platform facing a construction site, "
    "with a coin-operated telescope pointed at a crane. "
    "I paid the coin, looked, and felt the crane understood my disappointment."
)

MAX_LENGTH = 250


def prepare_output_dir():
    """Return the output directory, creating it when missing."""
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return out_dir


def validate_text(text):
    """Check the entry text against the competition gate before writing."""
    if len(text) > MAX_LENGTH:
        raise ValueError("entry text exceeds 250 characters")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError("entry text must be 1-250 characters")
    if text.endswith("\n"):
        raise ValueError("entry text must not end with a newline")
    if "!" in text:
        raise ValueError("entry text must not contain an exclamation mark")
    if text.count(".") > 2:
        raise ValueError("entry text must be at most 2 sentences")
    return text


def write_entry(out_dir, text):
    """Write the validated text to entry.txt with no trailing newline."""
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def main():
    out_dir = prepare_output_dir()
    text = validate_text(ENTRY_TEXT)
    write_entry(out_dir, text)


if __name__ == "__main__":
    main()
