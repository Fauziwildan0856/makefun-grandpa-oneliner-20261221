"""Entry 'The Qi Revelation' for make.fun's "Grandpa's Funniest One-Liner" bounty."""

import os
from pathlib import Path

ENTRY = (
    "Kids, your grandma beat me 312-298 at Scrabble with 'qi,' "
    "so after 54 years I'm checking the attic for a second, "
    "much smarter husband."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert written.strip(), "entry.txt must not be empty"
    assert 1 <= len(written) <= 200, "entry.txt must be 1-200 characters"
    print(f"Wrote {entry_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
