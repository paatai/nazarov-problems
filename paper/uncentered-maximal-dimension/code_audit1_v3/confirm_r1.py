#!/usr/bin/env python3
"""Paper audit 1, version 3, confirmation of revision 1: are F1-F7 of AUDIT_paper_1_v3.md in place in main.tex?

F1, F2, F3, F5, F6 must appear verbatim; F4 and F7 were replaced by the other audit's wording (checked here as quoted
by the coordinator). No Old string of F1-F7 may remain. Run: python3 confirm_r1.py
"""
import hashlib, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "main.tex"), encoding="utf-8").read()
print("main.tex md5", hashlib.md5(src.encode("utf-8")).hexdigest(), "(expected 5e61daf2dacc1af292ab447aa34b8d91)")

cf = open(os.path.join(HERE, "check_fixes.py"), encoding="utf-8").read()
FIXES = eval(cf[cf.index("FIXES = ") + 8:cf.index("]\n\nsrc =") + 1])
for name, old, new in FIXES:
    print("%-26s Old remaining: %d   New verbatim: %d" % (name, src.count(old), src.count(new)))

SUBST = {
    "F4 (other audit's wording)":
        r"Theorem~\ref{thmDF}(c) gives explicit bounds for every $\lambda\in(0,1]$, but only for"
        r" $p<1/(1-\gamma_n(\lambda))$, and bounds independent of $n$ only for $p<1+\lambda$; both ranges shrink to"
        r" $p=1$ as $\lambda\to0$;",
    "F7 (other audit's wording)":
        r"homeomorphic to an annulus if $m>r$ and to a disc if $m=r$, and its tiling by squares touching the boundary"
        r" (Trotter's Theorem~2, or Theorem~1 if $m=r$; Section~\ref{sec:trotter})",
}
for name, s in SUBST.items():
    print("%-26s occurs %d time(s)" % (name, src.count(s)))

print("Proposition 6.9 hypothesis 'm\\ge r' present:", bool(re.search(r"m\\ge r", src)))
print("acknowledgment sentence occurrences:", src.count("This work was done with Grok Bot and Cursor agents."))
for key in ("Me03", "Al11", "GK98"):
    print("\\cite{%s}: %d, \\bibitem{%s}: %d" % (key, len(re.findall(r"\\cite\{%s\}" % key, src)), key,
                                               len(re.findall(r"\\bibitem\[%s\]\{%s\}" % (key, key), src))))
