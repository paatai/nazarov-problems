"""Paper audit 2 (version 2): list the line-level changes between version 1 (commit 0982f6da) and version 2 of main.tex.

For each changed or deleted version-1 line, print a word-level summary of what was removed and what was added.
Run: python3 v1v2_hunks.py main_v1.tex main.tex > v1v2_hunks_output.txt
"""
import difflib
import sys

v1 = open(sys.argv[1], encoding="utf-8").read().split("\n")
v2 = open(sys.argv[2], encoding="utf-8").read().split("\n")
sm = difflib.SequenceMatcher(a=v1, b=v2, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    print("%s v1 l.%d-%d -> v2 l.%d-%d" % (tag, i1 + 1, i2, j1 + 1, j2))
    if tag == "insert":
        for line in v2[j1:j2]:
            print("   + %s" % line[:110])
        continue
    old = " ".join(v1[i1:i2]).split(" ")
    new = " ".join(v2[j1:j2]).split(" ")
    ws = difflib.SequenceMatcher(a=old, b=new, autojunk=False)
    for t, a1, a2, b1, b2 in ws.get_opcodes():
        if t == "equal":
            continue
        rem = " ".join(old[a1:a2])
        add = " ".join(new[b1:b2])
        print("   [%s] -%s" % (t, rem[:400]))
        print("   [%s] +%s" % (t, add[:400] + (" ...(%d chars)" % len(add) if len(add) > 400 else "")))
