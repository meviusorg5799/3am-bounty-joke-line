#!/usr/bin/env python3
"""Write the 3AM bounty joke entry to /output/entry.txt.

Reads entry.txt beside this script, validates the make.fun gate
(UTF-8, 1-140 characters, not only whitespace, exactly one line),
and writes the line plus a trailing newline to the output directory.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        print(f"error: source entry not found: {source}", file=sys.stderr)
        return 1
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    line = text.rstrip("\r\n")
    if "\n" in line or "\r" in line:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 140:
        print(
            f"error: entry must be 1-140 characters, got {len(line)}",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
