"""Last Slice, One Line — make.fun entry.

Writes one line, in the voice of the last slice of pizza nobody took,
to $MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only.
"""

import os
from pathlib import Path

TEXT = "They closed the lid like I was evidence, and now I sit in the dark rehearsing my alibi for the fridge light."


def main() -> None:
    # The output directory is provided by the grader; create it if missing.
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    text = TEXT
    assert 1 <= len(text) <= 140, f"text length {len(text)} out of range"
    assert text == text.strip(), "text must not start or end with whitespace"
    entry = out_dir / "entry.txt"
    entry.write_bytes(text.encode("utf-8"))
    read_back = entry.read_text(encoding="utf-8")
    assert read_back == text, "read-back mismatch"
    assert len(read_back) == len(text), "read-back length mismatch"
    assert read_back.encode("utf-8") == text.encode("utf-8"), "byte mismatch"


if __name__ == "__main__":
    main()
