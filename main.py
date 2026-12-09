#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes the entry -- one commit-message line -- to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

ENTRY = "refactor: small cleanup, 214 files changed, tests pass (I checked none)"


def main() -> None:
    # The gate: UTF-8 text, 1 to 140 characters, one line, not only whitespace.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY and ENTRY.strip() != ""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
