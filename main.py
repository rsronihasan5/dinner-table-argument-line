#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one plain-text sentence stating an unpopular food opinion to
/output/entry.txt (or the path given as argv[1] / OUTPUT_PATH).
Standard library only. Deterministic: byte-identical on every run.
"""

import os
import sys

ENTRY = (
    "Thanksgiving turkey is the only bird we cook dry on purpose and "
    "then pretend is a tradition instead of a mistake, year after year."
)

MAX_CHARS = 180


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "OUTPUT_PATH", "/output/entry.txt"
    )

    # Gate checks, mirroring the competition gate: UTF-8 text, 1-180
    # characters, not only whitespace, a single line.
    if not ENTRY.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    data = ENTRY.encode("utf-8")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)

    # Write-back verification: re-read the file and confirm it holds
    # exactly the entry bytes, nothing more or less (no trailing newline
    # added, no truncation, no encoding surprise). Fail loudly instead
    # of leaving a bad file in place.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print(
            "error: write-back verification failed: file bytes differ "
            f"from entry ({len(written)} bytes on disk, "
            f"{len(data)} expected)",
            file=sys.stderr,
        )
        return 1
    if len(written.decode("utf-8")) != len(ENTRY):
        print("error: write-back verification failed: char count mismatch",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
