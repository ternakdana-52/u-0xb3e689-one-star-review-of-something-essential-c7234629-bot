#!/usr/bin/env python3
"""One-Star Review of Something Essential — Wi-Fi.

Writes a single deadpan one-star review of Wi-Fi to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic, no network,
no randomness.
"""

import os
import sys

REVIEW = (
    "One star. Works flawlessly all day, then vanishes the second "
    "I actually need it. No warning, no apology, just loading."
)


def main() -> int:
    text = REVIEW
    if not (1 <= len(text) <= 160):
        print(f"invalid length: {len(text)} chars (need 1-160)", file=sys.stderr)
        return 1
    if not text.strip():
        print("invalid: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("invalid: entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("invalid: entry contains control characters", file=sys.stderr)
        return 1
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Verify by reading back: what was written must match exactly.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        print("verification failed: written text does not match", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
