"""One-Star Earth: An Alien's Verdict — entry writer.

Writes the final review text to /output/entry.txt.
"""

import os

TEXT = "The famous viewpoint was a fenced platform facing a construction site, with a coin-operated telescope pointed at a crane. I paid the coin, looked, and felt the crane understood my disappointment."

OUTPUT_DIR = os.environ.get("ENTRY_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
