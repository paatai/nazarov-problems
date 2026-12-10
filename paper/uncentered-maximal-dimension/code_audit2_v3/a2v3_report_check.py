"""Paper audit 2 (version 3): check that the Old/New blocks of AUDIT_paper_2_v3.md are, character for character,
the strings of a2v3_fixes_check.FIXES (which are checked against main.tex and built there).
Usage: python3 a2v3_report_check.py > a2v3_report_check.txt
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from a2v3_fixes_check import FIXES  # noqa: E402

report = open(os.path.join(HERE, "..", "AUDIT_paper_2_v3.md"), encoding="utf-8").read()
blocks = re.findall(r"```latex\n(.*?)\n```", report, re.S)
print("latex blocks in the report:", len(blocks), " expected:", 2 * len(FIXES))
ok = len(blocks) == 2 * len(FIXES)
for k, (name, old, new) in enumerate(FIXES):
    if 2 * k + 1 >= len(blocks):
        break
    bo, bn = blocks[2 * k], blocks[2 * k + 1]
    good = bo == old and bn == new
    ok &= good
    print(f"{name:26s} Old {'==' if bo == old else '!='} script, New {'==' if bn == new else '!='} script")
tex = open(os.path.join(HERE, "..", "main.tex"), encoding="utf-8").read()
counts = [tex.count(blocks[2 * k]) for k in range(len(blocks) // 2)]
print("occurrences in main.tex of each Old block:", counts)
ok &= all(c == 1 for c in counts)
print("RESULT:", "REPORT MATCHES SCRIPT" if ok else "MISMATCH")
