"""Sanity check of the decoupling estimate in Proposition F (constructor_B.md, B2).

For E = F1 cap {Dx in H}, F1 a union of k1 arcs, H any measurable set, D >= 2 diam(Lambda), compare
||T_E - mu(H) T_{F1}|| on L^2_Lambda with K mu(H)^{1/2} (2 diam Lambda + 1)^{1/2} / D, K = (4/sqrt 3) k1 (1+R)^{1/2}.
H is a union of a few arcs, or of many random arcs.
"""
import numpy as np
from collections import Counter
from itertools import combinations

rng = np.random.default_rng(7)


def hat_on(lo, hi, r):
    """hat chi(r) = int e(-r x) dx over the union of the arcs [lo_i, hi_i), for integer r."""
    out = np.zeros(len(r), dtype=complex)
    for s in range(0, len(lo), 20000):
        a, b = lo[s:s + 20000], hi[s:s + 20000]
        for idx, rr in enumerate(r):
            if rr == 0:
                out[idx] += np.sum(b - a)
            else:
                out[idx] += np.sum(np.exp(-2j * np.pi * rr * a) - np.exp(-2j * np.pi * rr * b)) / (2j * np.pi * rr)
    return out


def gram(lo, hi, lam):
    diff = lam[:, None] - lam[None, :]
    r = np.unique(diff)
    h = dict(zip(r.tolist(), hat_on(lo, hi, r)))
    return np.vectorize(h.get, otypes=[complex])(diff)


def intersect_with_preimage(F1, H, D):
    j = np.arange(D)
    A = ((j[:, None] + H[:, 0][None, :]) / D).ravel()
    B = ((j[:, None] + H[:, 1][None, :]) / D).ravel()
    los, his = [], []
    for a, b in F1:
        lo, hi = np.maximum(a, A), np.minimum(b, B)
        keep = hi > lo
        los.append(lo[keep])
        his.append(hi[keep])
    return np.concatenate(los), np.concatenate(his)


def random_arcs(k):
    pts = np.sort(rng.random(2 * k))
    return pts.reshape(k, 2)


def sidon_greedy(n, start, used):
    S, diffs = [], set()
    x = start
    while len(S) < n:
        x += int(rng.integers(1, 4))
        if x in used:
            continue
        nd = {x - s for s in S}
        if nd & diffs or len(nd) < len(S):
            continue
        diffs |= nd | {-d for d in nd}
        S.append(x)
    return S


def R_of(S):
    c = Counter(a - b for a, b in combinations(sorted(S), 2))
    return max(c.values()) if c else 0


for label, karcs in (("H = 1-3 arcs", (1, 4)), ("H = 40-400 random arcs", (40, 401))):
    worst, cases = 0.0, 0
    for trial in range(40):
        n = int(rng.integers(4, 9))
        L1 = sidon_greedy(n, 0, set())
        L2 = sidon_greedy(n, int(rng.integers(0, 3)), set(L1))
        assert not set(L1) & set(L2)
        lam = np.array(sorted(set(L1) | set(L2)))
        R = max(R_of(L1), R_of(L2))
        diam = int(lam.max() - lam.min())
        k1 = int(rng.integers(1, 4))
        F1 = random_arcs(k1)
        H = random_arcs(int(rng.integers(*karcs)))
        muH = float(np.sum(H[:, 1] - H[:, 0]))
        GF1 = gram(F1[:, 0], F1[:, 1], lam)
        for D in (2 * diam, 4 * diam, 16 * diam):
            lo, hi = intersect_with_preimage(F1, H, D)
            M = gram(lo, hi, lam) - muH * GF1
            lhs = np.max(np.abs(np.linalg.eigvalsh((M + M.conj().T) / 2)))
            rhs = (4 / np.sqrt(3)) * k1 * np.sqrt(1 + R) * np.sqrt(muH) * np.sqrt(2 * diam + 1) / D
            worst = max(worst, lhs / rhs)
            cases += 1
            if trial < 2:
                print(f"[{label}] #Lambda={len(lam)} diam={diam} R={R} k1={k1} #arcs(H)={len(H)} "
                      f"mu(H)={muH:.3f} D={D}: norm = {lhs:.3e}, bound = {rhs:.3e}")
    print(f"[{label}] max ratio (norm / bound) over {cases} cases: {worst:.3f}")
