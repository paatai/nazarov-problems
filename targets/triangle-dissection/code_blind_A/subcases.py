#!/usr/bin/env python3
"""Second-level split: CASE.cnf + all 2^m sign patterns of the unit clauses x_v (v in VARS_IDX, prototype tiles).

usage: subcases.py CASE.cnf META.json OUTPREFIX v1 v2 ...   (v = unit indices; exhaustive by construction)
"""
import sys, json, hashlib, itertools

case, metap, prefix = sys.argv[1], sys.argv[2], sys.argv[3]
vs = [int(x) for x in sys.argv[4:]]
X = json.load(open(metap))["X"]
head, body = open(case).read().split("\n", 1)
_, _, nv, nc = head.split()
for bits in itertools.product([0, 1], repeat=len(vs)):
    extra = [[X[v] if b else -X[v]] for v, b in zip(vs, bits)]
    data = ("p cnf %s %d\n" % (nv, int(nc) + len(extra)) + body +
            "".join(" ".join(map(str, c)) + " 0\n" for c in extra)).encode()
    tag = "".join(map(str, bits))
    path = "%s_s%s.cnf" % (prefix, tag)
    open(path, "wb").write(data)
    print(tag, path, hashlib.md5(data).hexdigest())
