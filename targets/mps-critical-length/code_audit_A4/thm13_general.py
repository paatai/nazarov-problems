# Curated by Paata Ivanisvili
"""Theorem 13 beyond short defect blocks: long stretches S outside Z of density < 1 between long integer runs.  m is chosen greedily with bounded
partial sums (M2); sigma = nearest free integer (M3).  Then the role of (M2): the same sets with m = floor (partial sums unbounded)."""
import numpy as np
from dual_A4 import run


def make(runs, stretches, gap, rng):
    pts, last = [], -1.
    for a, b in zip(runs, stretches):
        n = np.ceil(last + 1 - 1e-12); pts += list(n + np.arange(a)); last = pts[-1]
        x = last + 1.3
        for _ in range(b):
            x = x if abs(x - round(x)) > .02 else x + .05
            pts.append(x); last = x; x += gap(rng)
    return np.array(pts)


def greedy(lam, bad=False):
    isR = np.abs(lam - np.round(lam)) < 1e-9; R = set(int(round(x)) for x in lam[isR]); S = np.where(~isR)[0]; mm, s, last = [], 0., -10 ** 9
    for j, k in enumerate(S):
        x = lam[k]; nxt = lam[S[j + 1]] if j + 1 < len(S) else np.inf
        cand = [n for n in range(int(np.floor(x)) - 1, int(np.ceil(x)) + 2) if n > last and n not in R and n < np.ceil(nxt)]
        cand = [int(np.floor(x))] if bad and np.floor(x) > last else cand; n = min(cand, key=lambda n: (abs(s + n - x), abs(n - x))); mm.append(n); s += n - x; last = n
    mm = np.array(mm); used = R | set(mm.tolist()); assert np.all(np.diff(mm) > 0) and not set(mm.tolist()) & R
    sg = np.array([min((q for q in range(int(round(x)) - 40, int(round(x)) + 41) if q not in used), key=lambda q: abs(q - x)) for x in lam[S]])
    n = np.round(lam[S]).astype(int); sg = np.array([a if a not in used else b for a, b in zip(n, sg)])
    return S, isR, mm, sg, (np.abs(mm - lam[S]).max(), np.abs(np.cumsum(mm - lam[S])).max(), np.abs(sg - lam[S]).max())


if __name__ == '__main__':
    for name, gap in (('gaps 1.25', lambda r: 1.25 + .003), ('gaps 1+U(0,.5)', lambda r: 1 + .5 * r.random()), ('gaps 2^(1/2)', lambda r: 2 ** .5)):
        for mult in (1, 2, 4):
            rng = np.random.default_rng(4); lam = make([12 * mult, 20 * mult, 30 * mult], [15 * mult, 25 * mult, 10 * mult], gap, rng)
            run("%s, scale %d" % (name, mult), lam, 0, mat=greedy)
    print("m = floor, (M2) violated:")
    for mult in (1, 2, 4):
        rng = np.random.default_rng(4); lam = make([12 * mult, 20 * mult, 30 * mult], [15 * mult, 25 * mult, 10 * mult], lambda r: 1 + .5 * r.random(), rng)
        run("gaps 1+U(0,.5), scale %d" % mult, lam, 0, mat=lambda l: greedy(l, True))
