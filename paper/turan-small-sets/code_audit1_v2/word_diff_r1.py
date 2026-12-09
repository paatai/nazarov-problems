"""Word-level diff of main.tex between two commits, one block per changed line.

Usage: python3 word_diff_r1.py OLD_COMMIT NEW_COMMIT
"""
import difflib
import re
import subprocess
import sys

old_c, new_c = sys.argv[1:3]
path = "paper/turan-small-sets/main.tex"


def show(commit):
    return subprocess.run(["git", "show", f"{commit}:{path}"], capture_output=True,
                          text=True, check=True, cwd="/workspace").stdout.split("\n")


old, new = show(old_c), show(new_c)
print(f"lines: old {len(old)}, new {len(new)}")
assert len(old) == len(new)
tok = re.compile(r"\s+|[^\s]+")
for i, (a, b) in enumerate(zip(old, new), 1):
    if a == b:
        continue
    ta, tb = tok.findall(a), tok.findall(b)
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    print(f"=== line {i}")
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        ctx_l = "".join(ta[max(0, i1 - 12):i1])
        ctx_r = "".join(ta[i2:i2 + 12])
        print(f"  [{op}] ...{ctx_l}")
        print(f"     OLD: {''.join(ta[i1:i2])}")
        print(f"     NEW: {''.join(tb[j1:j2])}")
        print(f"     ...{ctx_r}")
