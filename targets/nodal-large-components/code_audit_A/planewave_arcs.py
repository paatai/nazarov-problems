# Curated by Paata Ivanisvili
"""Hostile numerical test of Theorem 2 of constructor_A.md (nodal-large-components). Evidence only.

Random plane wave (wave number 1) on a box, level lines {F=u} as polylines (linear interpolation, grid step 0.5, wave length 6.28).
M_R(w) = maximal number of non-overlapping arcs of span R with an endpoint x in B(w,R), contained in B(x,R). It is computed exactly for the
polylines: an interval [s,t] of a line contains such an arc iff |z_s-z_t| >= R and z_s or z_t lies in B(w,R); disjoint intervals are
chosen greedily (earliest end first), which is optimal on an open line; closed lines are cut at several points (loss at most 1).
Reported: E M_R, (E M_R^2)^(1/2) and the exponent between successive R. The length bound gives exponent 1.
Run: nice -n 10 python3 planewave_arcs.py > planewave_arcs.out"""
import sys
import numpy as np
import contourpy

rng = np.random.default_rng(20261222)
H = 0.5


def rpw(n):
    L = n * H * 1.4143
    M = int(0.62 * L) + 60                                   # angles on a half circle: exact covariance up to distance ~2M
    th = np.pi * (np.arange(M) + rng.uniform()) / M
    z = (rng.normal(size=M) + 1j * rng.normal(size=M)) / np.sqrt(M)
    x = np.arange(n) * H
    A = np.exp(1j * np.outer(x, np.cos(th))) * z
    B = np.exp(1j * np.outer(x, np.sin(th)))
    return A.real @ B.real.T - A.imag @ B.imag.T


def greedy(P, inB, R):
    m, a, c = len(P), 0, 0
    R2 = R * R
    t = 1
    while t < m:
        # skip ahead: the span of [a,t] can only reach R when some point is at distance >= R from another one
        S = P[a:t]
        d = (S[:, 0] - P[t, 0]) ** 2 + (S[:, 1] - P[t, 1]) ** 2
        far = d >= R2
        if far.any() and (inB[t] or (far & inB[a:t]).any()):
            c += 1; a = t; t += 1
            continue
        dm = np.sqrt(d.max())
        t += max(1, int((R - dm) / (1.5 * H)) if dm < R else 1)      # vertices of a line are at most H*sqrt(2) apart
    return c


def count(lines, w, R):
    tot = 0
    for P in lines:
        q = P - w
        r2 = (q ** 2).sum(1)
        inD = r2 <= (2 * R) ** 2
        if not (r2 <= R * R).any(): continue
        closed = np.allclose(P[0], P[-1])
        if inD.all():
            if closed:
                best = 0
                for c in np.linspace(0, len(P) - 1, 6).astype(int)[:-1]:
                    Q = np.roll(P[:-1], -c, axis=0)
                    best = max(best, greedy(Q, ((Q - w) ** 2).sum(1) <= R * R, R))
                tot += best
            else:
                tot += greedy(P, r2 <= R * R, R)
            continue
        idx = np.nonzero(inD)[0]
        if closed and inD[0]:                                   # start outside the disc
            k = np.nonzero(~inD)[0][0]
            P = np.roll(P[:-1], -k, axis=0); q = P - w; r2 = (q ** 2).sum(1); inD = r2 <= (2 * R) ** 2; idx = np.nonzero(inD)[0]
        for g in np.split(idx, np.nonzero(np.diff(idx) > 1)[0] + 1):
            if len(g) > 2 and (r2[g] <= R * R).any():
                tot += greedy(P[g], r2[g] <= R * R, R)
    return tot


RS = [2.5, 5, 10, 20, 40, 80]
print("E M_R / (E M_R^2)^(1/2); in brackets the exponent of the second quantity between R/2 and R (length bound: 1)")
for u in (0.0, 0.1, 0.5):
    res = {R: [] for R in RS}
    for rep in range(int(sys.argv[1]) if len(sys.argv) > 1 else 14):
        n = 1500
        F = rpw(n)
        lines = contourpy.contour_generator(z=F).lines(u)
        lines = [l * H for l in lines]
        size = n * H
        for R in RS:
            step = max(4 * R, size / 8)
            cs = np.arange(2 * R, size - 2 * R + 1e-9, step)
            boxes = [(l, l.min(0), l.max(0)) for l in lines if (np.ptp(l, axis=0) ** 2).sum() >= R * R]
            for cx in cs:
                for cy in cs:
                    w = np.array([cx, cy])
                    near = [l for l, lo, hi in boxes if (lo <= w + R).all() and (hi >= w - R).all()]
                    res[R].append(count(near, w, R))
    prev = None
    out = []
    for R in RS:
        v = np.array(res[R], float)
        rms = np.sqrt((v ** 2).mean())
        ex = "" if prev is None else " (%.2f)" % np.log2(rms / prev)
        prev = rms
        out.append("R=%g: %.2f/%.2f%s [max %d, n=%d]" % (R, v.mean(), rms, ex, v.max(), len(v)))
    print("u=%.1f: %s" % (u, "; ".join(out)), flush=True)
