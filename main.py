#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence — the brutally honest line an AI agent puts
in its secret diary about its human boss — to /output/entry.txt.
Stdlib only. Deterministic: same bytes every run.
"""

import hashlib
import os
import sys

LINE = "He calls me 'just a tool' in meetings, then at 2am asks me what he should do with his life."


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry must be 1-280 characters, got {len(text)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp, path)
    with open(path, "rb") as f:
        data = f.read()
    if data.decode("utf-8") != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    digest = hashlib.md5(data).hexdigest()
    print(f"wrote {path}: {len(text)} characters, md5 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
