#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Writes exactly one line (max 120 characters): the first text a mom
sends right after learning to text. All caps, because she has not
found the caps-lock key yet; a dinner summons, because that is what
moms text about; and a firm instruction not to reply, because reading
replies is lesson two.

Output: entry.txt in MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else
/output. No dependence on the current working directory.
"""

import os
import sys
from pathlib import Path

LINE = (
    "HELLO THIS IS MOM, I LEARNED TEXTING. DINNER SUNDAY, DON'T BE LATE. "
    "DO NOT REPLY, I CAN'T READ REPLIES YET. LOVE, MOM"
)
MAX_CHARS = 120


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, max {MAX_CHARS}")


def output_dir() -> Path:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read back and verify exactly what landed on disk.
    written = target.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise RuntimeError(f"read-back mismatch: {written!r}")
    validate(written.rstrip("\n"))
    print(LINE)
    print(f"({len(LINE)}/{MAX_CHARS} characters, written to {target})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
