# Curated by Paata Ivanisvili
"""Numerical values of B on (1,sqrt3) from the arc construction (floating point with 40 digits, not certified), compared with the
certified enclosures W(x) <= B(x) <= W((1-2^{-21})x) of paper/cww-constant (tables 1 and 2 there)."""
from arcs import *
import sys
def evalB(T, x, depth=26):
    """B at x: descend through the arcs; inside a gap that is not refined further use the corner bridge"""
    i = 0
    while not (T.arcs[Fr(i)].__dict__.get('r', ONE) <= x and (not hasattr(T.arcs[Fr(i + 1)], 'q') or x <= T.arcs[Fr(i + 1)].r)):
        i += 1
    s, t = Fr(i), Fr(i + 1)
    B = T.arcs[t]
    if x >= B.q: return B.v(x), t
    while True:
        m = (s + t) / 2
        if m not in T.arcs: break
        A = T.arcs[m]
        if A.q <= x <= A.r: return A.v(x), m
        if x < A.q: t = m
        else: s = m
    r, q = T.arcs[s].r, T.arcs[t].q; vr, vq = T.arcs[s].v(r), T.arcs[t].v(q)
    for k in range(depth):
        m = M(r, q); vm = (vr + vq) / 2
        if x < m: q, vq = m, vm
        else: r, vr = m, vm
    # linear in Phi
    f = (Phi(x) - Phi(q)) / (Phi(r) - Phi(q))
    return (vq + (vr - vq) * f).mid(), (s, t)
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    T = Tree(4)
    for i in range(0, 3): T.refine(Fr(i), Fr(i + 1), n, 16)
    T.gap(Fr(3), Fr(4))
    lo = {"1.05": ".4637180124", "1.10": ".4292885149", "1.15": ".3966960065", "1.20": ".3658957028", "1.25": ".3368512583", "1.30": ".3095623245",
          "1.35": ".2839838093", "1.40": ".2600733223", "1.45": ".2369426199", "1.50": ".2153063104", "1.55": ".1952296515", "1.60": ".1766489704", "1.65": ".1594862264", "1.70": ".1436703849"}
    up = {"1.05": ".4637183666", "1.10": ".4292888666", "1.15": ".3966963540", "1.20": ".3658960455", "1.25": ".3368515941", "1.30": ".3095626522",
          "1.35": ".2839841279", "1.40": ".2600736307", "1.45": ".2369429303", "1.50": ".2153066087", "1.55": ".1952299371", "1.60": ".1766492430", "1.65": ".1594864859", "1.70": ".1436706307"}
    ok = True
    for x in lo:
        v, lab = evalB(T, arb(x).mid())
        g = float(lo[x]) <= float(v) <= float(up[x]); ok = ok and g
        print("x=%s  B=%s  (certified enclosure of the earlier paper [%s,%s]) %s" % (x, v.str(16, radius=False), lo[x], up[x], g))
    print("all values inside the earlier certified enclosures:", ok)
