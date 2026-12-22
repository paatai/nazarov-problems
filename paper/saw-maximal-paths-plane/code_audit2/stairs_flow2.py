# Curated by Paata Ivanisvili
"""Lemma 3.1, second test.  (a) loads at the sites whose coordinates all have absolute value >= 6: their ancestors in the flow have no coordinate 0,
so the bounds of the proof must hold without any error term.  (b) are there |D_m| disjoint chains for larger m, d = 4?"""
from stairs_flow import *

for d, m in ((3, 40), (3, 90), (4, 36), (5, 34)):
    n, k, mx, arcs, lev, D, load = test(d, m); b = d-1; bound = [1, 1-1/(2*b), 1, 1-1/(4*b*b), 1, 1]
    inner = [x for x in lev if min(map(abs, x)) >= 6 and lev[x] <= 5]
    r = [max([load[x] for x in inner if lev[x] == h] or [0]) for h in range(6)]
    print("(a) d=%d m=%d: %d sites; loads on levels 0..5 away from the coordinate planes %s | bounds of the proof %s | %s" % (d, m, len(inner), " ".join("%.4f" % t for t in r), " ".join("%.4f" % t for t in bound), all(x <= y+1e-12 for x, y in zip(r, bound))), flush=True)
for d, m in ((4, 20), (4, 28)):
    n, k, mx, arcs, lev, D, load = test(d, m); val, ch = disjoint(arcs, lev, D)
    print("(b) d=%d m=%d: disjoint chains %d of %d" % (d, m, val, k), flush=True)
