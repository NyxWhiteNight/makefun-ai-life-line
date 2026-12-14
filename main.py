"""One-liner entry for the make.fun "One Line, Real Laughs: Life With AI Assistants" bounty."""

import os
from pathlib import Path

ENTRY = "My AI assistant remembers everything, so I've outsourced my memory and kept only the anxiety."


def validate_entry(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry must be 1-140 characters")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
