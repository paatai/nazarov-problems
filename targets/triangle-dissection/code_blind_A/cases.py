#!/usr/bin/env python3
"""Split a --chars CNF into the cases A = a (a = 0..k), A = number of units of Q in up-cells.

usage: cases.py BASE.cnf OUTPREFIX
Case a = BASE + unit clauses  o_a  (if a >= 1)  and  -o_{a+1}  (if that output exists), where o_j <-> (A >= j) are the
outputs of the exact unary counter in BASE.  In every model of BASE exactly one case holds, so BASE is UNSAT iff all
cases are UNSAT.
"""
import sys, json, hashlib

base, prefix = sys.argv[1], sys.argv[2]
meta = json.load(open(base + ".meta.json"))
o = meta["oA_ud"]
k = meta["k"]
lines = open(base).read().split("\n", 1)
hdr = lines[0].split()
nv, nc = int(hdr[2]), int(hdr[3])
body = lines[1]
for a in range(0, k + 1):
    extra = []
    if a >= 1:
        extra.append([o[a]] if o[a] is not None else [])
    if a + 1 < len(o) and o[a + 1] is not None:
        extra.append([-o[a + 1]])
    data = ("p cnf %d %d\n" % (nv, nc + len(extra)) + body +
            "".join(" ".join(map(str, c)) + (" 0\n" if c else "0\n") for c in extra)).encode()
    path = "%s_A%d.cnf" % (prefix, a)
    open(path, "wb").write(data)
    print(a, path, hashlib.md5(data).hexdigest())
