"""Sentence-level diff of main.tex between two commits.

Usage: python3 sentence_diff_r1.py OLD_COMMIT NEW_COMMIT
Prints, for each changed line, the old and new versions of every changed sentence.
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


split = re.compile(r"(?<=[.;:])\s+(?=[A-Z\\$(])")
old, new = show(old_c), show(new_c)
for i, (a, b) in enumerate(zip(old, new), 1):
    if a == b:
        continue
    sa, sb = split.split(a), split.split(b)
    sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False)
    print(f"=== line {i}")
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        print("  OLD: " + " ".join(sa[i1:i2]))
        print("  NEW: " + " ".join(sb[j1:j2]))
        print()
