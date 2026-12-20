#!/usr/bin/env python3
"""Write one original funny sick-day excuse to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
EXCUSE = (
    "I can't come in today — my goldfish just learned to cough "
    "and now we're both in quarantine."
)


def validate(text: str) -> None:
    """Enforce the bounty rules: one printable line, 1-160 characters."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 160, f"length {len(text)} out of range"
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text.isprintable(), "must be printable text"


def main() -> None:
    validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically via a sibling temp file so an interrupted run
    # never leaves a truncated entry.txt behind.
    tmp_path = OUTPUT_PATH.with_suffix(".txt.tmp")
    tmp_path.write_text(EXCUSE, encoding="utf-8")
    tmp_path.replace(OUTPUT_PATH)

    # Verify what landed on disk matches exactly before reporting success.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    validate(written)
    assert written == EXCUSE

    print(EXCUSE)


if __name__ == "__main__":
    main()
