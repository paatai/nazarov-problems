"""Audit 1 (v2): apply the required fixes of AUDIT_paper_1_v2.md to a copy of main.tex by exact string replacement.

Usage: python3 apply_fixes_test.py SRC_MAIN_TEX DST_MAIN_TEX
Checks that every old text occurs exactly once in the source, applies all replacements, and writes the result.
The fixes are read from AUDIT_paper_1_v2.md (fenced ```tex blocks after the lines 'Old' / 'New').
"""
import re
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
audit = Path(__file__).resolve().parent.parent / "AUDIT_paper_1_v2.md"
text = src.read_text()
md = audit.read_text()

req = md.split("## Required fixes", 1)[1].split("## Optional suggestions", 1)[0]
blocks = re.findall(r"^(Old|New)[^\n]*\n```tex\n(.*?)\n```", req, flags=re.S | re.M)
pairs = []
for i in range(0, len(blocks), 2):
    (k1, old), (k2, new) = blocks[i], blocks[i + 1]
    assert k1 == "Old" and k2 == "New", (i, k1, k2)
    pairs.append((old, new))

for n, (old, new) in enumerate(pairs, 1):
    c = text.count(old)
    print(f"replacement {n}: old text occurs {c} time(s) in source")
    assert c == 1, old[:80]

out = text
for old, new in pairs:
    assert out.count(old) == 1, old[:80]
    out = out.replace(old, new)
dst.write_text(out)
print(f"{len(pairs)} replacements applied; wrote {dst}")
