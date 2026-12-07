#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line, No Mercy: Roast Your Codebase.

Writes one line roasting a codebase — a specific flaw, landing as a
joke on the first read — to /output/entry.txt (with a local fallback
to output/entry.txt).
"""

import os

ENTRY = (
    "This codebase has more TODOs than code, a README that lies about "
    "everything, and a single test that only passes because it tests "
    "nothing."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text: str) -> bool:
    """Gate: UTF-8 text of 1-180 characters, not only whitespace,
    exactly one line."""
    if not isinstance(text, str):
        return False
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    return "\n" not in text and "\r" not in text


def main() -> None:
    if not validate(ENTRY):
        raise SystemExit("entry failed validation")
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
