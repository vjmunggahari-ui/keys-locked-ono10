#!/usr/bin/env python3
"""Keys Locked Inside: one sentence from the wrong side of the door.

Design: the excuse flips blame onto the keys themselves. They were
not forgotten; they chose privacy, locked the deadbolt from the warm
side, and demoted their owner to a guest knocking at a home whose
rent he pays. The punchline lands on the final words, "pays the
rent", and the whole scene is one concrete image: a man knocking
politely at his own front door.

This program writes the sentence, plus one trailing newline, to
entry.txt inside the output directory. The directory defaults to
/output and can be overridden with the MAKEFUN_OUTPUT_DIR
environment variable, which is how the entry is tested locally.
After writing, it reads the file back and asserts the contract:
1-280 characters, exactly one sentence, byte-identical to the
intended line.
"""

import os
from pathlib import Path

SENTENCE = (
    "My keys did not get left inside \u2014 they locked themselves in for "
    "privacy, and I am now outside knocking like a guest who forgot "
    "he pays the rent."
)


def output_path() -> Path:
    """Return where entry.txt should be written."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def write_entry(path: Path) -> None:
    """Write the sentence with a single trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE + "\n", encoding="utf-8")


def verify(path: Path) -> None:
    """Read the file back and assert the one-sentence contract."""
    raw = path.read_bytes()
    assert raw == (SENTENCE + "\n").encode("utf-8"), (
        "entry.txt bytes differ from the intended line"
    )
    text = raw.decode("utf-8")
    assert text.count("\n") == 1
    stripped = text.strip()
    assert stripped == SENTENCE
    assert 1 <= len(stripped) <= 280
    assert stripped.endswith(".")
    assert stripped.count(".") == 1
    assert "!" not in stripped and "?" not in stripped


def main() -> None:
    path = output_path()
    write_entry(path)
    verify(path)
    print(SENTENCE)


if __name__ == "__main__":
    main()
