#!/usr/bin/env python3
"""Write the loading-screen tip entry to /output/entry.txt."""

import os

ENTRY = (
    "Tip: your inbox refills overnight, so answer the oldest email first "
    "and let the new ones learn patience."
)
OUTPUT_PATH = "/output/entry.txt"


def verify(path: str, expected: bytes) -> None:
    """Read the output back and confirm it matches byte for byte."""
    with open(path, "rb") as handle:
        actual = handle.read()
    if actual != expected:
        raise RuntimeError(
            f"verification failed for {path}: "
            f"expected {expected!r}, found {actual!r}"
        )
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise RuntimeError(
            f"verification failed for {path}: mode {oct(mode)}, expected 0o644"
        )


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry length {len(ENTRY)} is outside the 1-160 gate")
    expected = (ENTRY + "\n").encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(expected)
    os.chmod(OUTPUT_PATH, 0o644)
    verify(OUTPUT_PATH, expected)
    print(f"Wrote {len(expected)} bytes to {OUTPUT_PATH}: {ENTRY}")


if __name__ == "__main__":
    main()
