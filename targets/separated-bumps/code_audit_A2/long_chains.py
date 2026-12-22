# Curated by Paata Ivanisvili
# Theorem A on long chains Q_0 > Q_1 > ... (halving, full mass, one or two heights of u): the quotient of testing_bounds.py must saturate.
import sys, numpy as np
sys.setrecursionlimit(20000)
from trees import *; from testing_bounds import growth, integral, lux
def chain(n, heights, split):
    """u = sum of heights[j] on nested sets; cube k has volume 2^-k; the mass of the lowest heights leaves at generation split"""
    root = None; prev = None
    H1, H2 = heights; vol = [2.0 ** -k for k in range(n + 1)]
    for k in range(n + 1):
        q = Node(); q.vol = vol[k]; q.kids = []; q.parent = prev; q.depth = n - k; q.x = None; q.atoms = []
        rem = vol[k] - (vol[k + 1] if k < n else 0.0)
        if k == split: q.atoms.append((min(rem, 1 / H1), min(H1, 1 / rem))); rem -= min(rem, 1 / H1)
        if k == n: q.atoms.append((min(rem, 1 / H2), min(H2, 1 / rem))); rem -= min(rem, 1 / H2)
        if rem > 0: q.atoms.append((rem, 0.0))
        if prev is not None: prev.kids.append(q)
        else: root = q
        prev = q
    def fin(q):
        for c in q.kids: fin(c)
        q.mass = sum(a * b for a, b in q.atoms) + sum(c.mass for c in q.kids); q.uQ = q.mass / q.vol
    fin(root); return root
for p in (2.0, 1.4, 3.0):
    for kind in ("loglog", "power", "stairs", "bigsteps"):
        Phi = growth(kind); I = integral(Phi, p); out = []
        for n in (10, 25, 50, 100, 200, 400):
            best = 0
            for H1, H2, sp in ((2.0 ** (n + 1), 2.0 ** (n + 2), n // 2), (2.0 ** (n // 2 + 1), 2.0 ** (n + 5), n // 2), (2.0 ** (n + 9), 2.0 ** (n + 1), n // 3)):
                R = chain(n, (H1, H2), sp); c = {q: lux(steps(q), q.vol, Phi) ** (-(p - 1)) for q in nodes(R)}
                best = max(best, best_v(R, c, p)[0] / R.mass / (1 + I))
            out.append("n=%d %.3f" % (n, best))
        print("p=%.1f %-9s I=%.2f : %s" % (p, kind, I, ", ".join(out)), flush=True)
