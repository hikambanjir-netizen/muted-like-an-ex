#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — one-line entry.

Writes the fridge's excuse to /output/entry.txt (falling back to a local
output/entry.txt when /output is not writable), then reads it back and
verifies the gate: UTF-8, one line, 1-100 chars, at most 15 words.
Pure Python standard library, fully deterministic.
"""

from pathlib import Path

LINE = "I sent three empty-shelf alerts. You muted me like an ex."

# Bounty gate: one UTF-8 line, 1-100 characters, at most 15 words.
MAX_CHARS = 100
MAX_WORDS = 15

PRIMARY_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("output/entry.txt")


def write_entry() -> Path:
    """Write LINE (plus a trailing newline) and return the path used."""
    for path in (PRIMARY_PATH, FALLBACK_PATH):
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE + "\n", encoding="utf-8")
            return path
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt to /output or ./output")


def verify(path: Path) -> str:
    """Read the entry back and check every gate condition."""
    raw = path.read_bytes()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    lines = text.splitlines()
    assert len(lines) == 1, f"expected exactly 1 line, got {len(lines)}"
    line = lines[0]
    assert 1 <= len(line) <= MAX_CHARS, (
        f"length {len(line)} outside 1-{MAX_CHARS} chars"
    )
    assert len(line.split()) <= MAX_WORDS, (
        f"{len(line.split())} words exceeds {MAX_WORDS}"
    )
    assert line == LINE, "written line does not match LINE constant"
    return line


def main() -> None:
    path = write_entry()
    line = verify(path)
    print(f"wrote {path}: {line}")
    print(f"verified: 1 line, {len(line)} chars, {len(line.split())} words")


if __name__ == "__main__":
    main()
