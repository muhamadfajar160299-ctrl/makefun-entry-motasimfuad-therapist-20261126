#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun one-liner entry.

Writes entry.txt: a single line (<=200 chars), the diagnosis an AI
therapist hands its human. Deterministic: same bytes every run.
"""

import pathlib

LINE = (
    "Diagnosis: terminal uniqueness. You are one of a kind, "
    "just like the other 8 billion people who told me that today."
)


def main() -> None:
    out = pathlib.Path(__file__).resolve().parent / "entry.txt"
    text = LINE.strip()
    # No trailing newline: the file bytes are exactly the judged line.
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "entry must be a single line"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars)")


if __name__ == "__main__":
    main()
