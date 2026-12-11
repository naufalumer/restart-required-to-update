"""Restart Required to Update: the honest one-line popup.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Entry: 145 chars, sha256 82c08846b65be73dd6973e877f562f5b2c2b921dc0f37b27b12aed73d5be4281.
"""

import os
import sys

ENTRY = "Restart required to install updates: your 40 unsaved tabs will close now, and the one tab you actually needed is the one you'll never find again."


def main() -> int:
    line = ENTRY
    if not 1 <= len(line) <= 199:
        print(f"entry must be 1-199 chars, got {len(line)}", file=sys.stderr)
        return 1
    if line != line.strip() or "\n" in line or "\r" in line:
        print("entry must be a single line with no leading/trailing whitespace", file=sys.stderr)
        return 1
    if not line.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
