#!/usr/bin/env python3
"""Confirmation of revision 1 (paper audit 1, version 3).

Compares the audited main.tex (commit 19ca333b) with revision 1 (commit 86a4355e):
  - lists every changed span (word level, with context);
  - checks that applying exactly the 11 announced replacements to the audited file gives revision 1 byte for byte;
  - checks that each Old occurred exactly once in the audited file and each New occurs exactly once in revision 1.

Usage: python3 confirm_rev1.py OLD_TEX NEW_TEX
"""
import difflib
import sys

old_path, new_path = sys.argv[1], sys.argv[2]
old = open(old_path, encoding="utf-8").read()
new = open(new_path, encoding="utf-8").read()

REPL = [
    ("1 audit 1 F1 (Remark 4.29(d))",
     "So there are no positive solutions near the cube, and",
     "So, to leading order, there are no positive solutions near the cube, and"),
    ("2 audit 1 F2 (Section 9)",
     "For this version, every script added below was rerun",
     "For version~2, every script added in that version was rerun"),
    ("3 scope paragraph after Theorem A' (Theorem B)",
     "which covers the configurations with one atom.",
     "which covers the zonoids with $\\mu_d\\ne0$, one atom and $\\mu_\\ell$ carried by at most one great circle."),
    ("4 credits: third write-up near the cube",
     "it also excluded solutions near the cube and",
     "it also excluded solutions near the cube in which the support values of the planar summands are comparable, and"),
    ("5 one-pass marker at the end of the proof of Lemma 4.35",
     "and $A\\le C$ if and only if $u\\le\\sqrt2$.\n\\end{proof}",
     "and $A\\le C$ if and only if $u\\le\\sqrt2$. \\onepass\n\\end{proof}"),
    ("6 credits: hostile audit of the fifth write-up (1)",
     "as the second blind reconstruction required.",
     "as the blind reconstruction of the fifth write-up required."),
    ("7 credits: hostile audit of the fifth write-up (2)",
     "is an observation of the second hostile audit.",
     "is an observation of the hostile audit of the fifth write-up."),
    ("8 proof of Lemma 4.30",
     "symbolically for $N=4$ by the second hostile audit",
     "symbolically for $N=4$ by the hostile audit of the fifth write-up"),
    ("9 Proposition 4.18 (audit 1 S1)",
     "These are $5n-3$ polynomial equations in the $6n-2$ positive unknowns",
     "These are $5n-3$ equations, polynomial after multiplication by powers of $A_0$ and $A_l$, in the $6n-2$ positive unknowns"),
    ("10 Remark 4.34(b) (audit 1 S2)",
     "there is a smaller certificate (",
     "there is a certificate with fewer multiplier terms ("),
    ("11 introduction: positivity certificates",
     "P\\'olya's theorem on positive forms \\cite{Pol28} and its extensions \\cite{Ste74,Han88};",
     "P\\'olya's theorem on positive forms \\cite{Pol28}, Handelman's theorem \\cite{Han88} and Stengle's Positivstellensatz \\cite{Ste74};"),
]

print("1. Changed spans (word level)")
ol, nl = old.split("\n"), new.split("\n")
assert len(ol) == len(nl), (len(ol), len(nl))
nspans = 0
for i, (a, b) in enumerate(zip(ol, nl), 1):
    if a == b:
        continue
    wa, wb = a.split(" "), b.split(" ")
    sm = difflib.SequenceMatcher(a=wa, b=wb, autojunk=False)
    for t, a1, a2, b1, b2 in sm.get_opcodes():
        if t == "equal":
            continue
        nspans += 1
        print(f"  line {i} [{t}]\n"
              f"    ...{' '.join(wa[max(0, a1 - 6):a1])} [OLD: {' '.join(wa[a1:a2])}] {' '.join(wa[a2:a2 + 4])}...\n"
              f"    ...{' '.join(wb[max(0, b1 - 6):b1])} [NEW: {' '.join(wb[b1:b2])}] {' '.join(wb[b2:b2 + 4])}...")
print(f"  changed lines: {sum(a != b for a, b in zip(ol, nl))}; changed word spans: {nspans}")

print("\n2. The 11 announced replacements")
ok = True
cur = old
for name, o, n in REPL:
    c_old, c_new_in_old, c_new = old.count(o), old.count(n), new.count(n)
    c_old_left = new.count(o) if o not in n else new.replace(n, "\0").count(o)
    good = c_old == 1 and c_new_in_old == 0 and c_new == 1 and c_old_left == 0
    ok &= good
    print(f"  {name}: Old in audited file {c_old}x, New in revision 1 {c_new}x, Old left in revision 1 {c_old_left}x -- "
          f"{'OK' if good else 'PROBLEM'}")
    cur = cur.replace(o, n, 1)
same = cur == new
ok &= same
print(f"\n3. audited file + exactly these 11 replacements == revision 1 (byte for byte): {same}")
print("\nRESULT:", "ALL OK" if ok else "PROBLEM")
sys.exit(0 if ok else 1)
