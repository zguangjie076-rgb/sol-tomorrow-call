"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence SOL/USD call for tomorrow to /output/entry.txt.
No network, no secrets, no dependencies.
"""
from pathlib import Path

SENTENCE = (
    "SOL closes at $62 tomorrow as buyers defending the $60 round-number "
    "floor soak up panic selling and squeeze shorts covering into the close."
)


MIN_LEN = 1
MAX_LEN = 160


def main() -> None:
    # Mirror the competition gate: 1-160 characters, not only whitespace.
    text = SENTENCE.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError("entry must be 1-160 non-blank characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
