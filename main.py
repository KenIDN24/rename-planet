#!/usr/bin/env python3
"""Rename the Planet — one-line entry.

Writes the entry line exactly to /output/entry.txt (no trailing newline).
Stdlib only, no network.
"""
import os

LINE = "Saturn is now 'The Hoarder' \u2014 it keeps every moon, every rock, and a ring of junk it swears it will use one day."

# Sealed gate: 1-200 characters (CHAR length; the em dash U+2014 is 1 char, 3 bytes).
assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside 1-200 chars"
assert LINE == LINE.strip(), "line has leading/trailing whitespace"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert "\ufeff" not in LINE, "line must not contain a BOM"
assert "  " not in LINE, "line must not contain a double space"
assert all(ord(c) >= 32 or c in "\t" for c in LINE), "line must not contain control characters"
assert len(LINE.split()) >= 3, "line must contain at least 3 words"

data = LINE.encode("utf-8")
assert data.decode("utf-8") == LINE, "UTF-8 round-trip failed"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
assert not os.path.islink(out_path), "output path must be a regular file, not a symlink"
with open(out_path, "wb") as f:
    f.write(data)
    f.flush()
    os.fsync(f.fileno())
assert os.path.getsize(out_path) == len(data), "output size mismatch"

# Read-back byte-for-byte verification.
with open(out_path, "rb") as f:
    back = f.read()
assert back == data, "read-back mismatch"
assert back.decode("utf-8") == LINE, "read-back decode mismatch"
assert len(LINE) == 112, f"expected exactly 112 chars, got {len(LINE)}"
print(LINE)
