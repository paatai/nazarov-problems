"""Hostile audit D: Proposition D8 (projective-plane set) -- VC dimensions and biclique bound.

PG(2,q), q prime: points and lines are 1-dim / 2-dim subspaces of F_q^3, incidence <p,l> = 0 mod q.
Constructor's set: E = U{(Z cap Omega_i) x I_j : point i not on line j}, with P(Z) = mu0.
  theta-sections (theta in I_j):  Z cap U_{i notin j} Omega_i      -> on cells: {points not on line j}
  omega-sections (omega in Z cap Omega_i): U_{j not through i} I_j -> on cells: {lines not through i}
  omega-sections (omega notin Z):  EMPTY SET (present whenever mu0 < 1).
Points of Omega in the same cell (or outside Z) cannot be separated, so the VC dimension of each
section family equals that of the corresponding family of cell-sets (plus the empty set where present).
Also checks max |X'||Y''| over incidence-free pairs against q n^2/(q+1)^2.
"""
import itertools
import numpy as np


def pg2(q):
    vecs = []
    for v in itertools.product(range(q), repeat=3):
        if v == (0, 0, 0):
            continue
        # normalise: first nonzero coordinate = 1
        k = next(i for i in range(3) if v[i] != 0)
        if v[k] != 1:
            continue
        vecs.append(v)
    n = len(vecs)
    inc = np.zeros((n, n), dtype=bool)
    for a, p in enumerate(vecs):
        for b, l in enumerate(vecs):
            inc[a, b] = (sum(x * y for x, y in zip(p, l)) % q) == 0
    return inc  # inc[point, line]


def vc_dim(sets, ground, kmax=5):
    sets = [frozenset(s) for s in sets]
    best = 0
    for k in range(1, kmax + 1):
        found = False
        for T in itertools.combinations(ground, k):
            Tset = frozenset(T)
            pats = {s & Tset for s in sets}
            if len(pats) == 2 ** k:
                found = True
                witness = T
                break
        if found:
            best = k
            last = witness
        else:
            break
    return best, (last if best > 0 else None)


for q in [2, 3, 5]:
    inc = pg2(q)
    n = inc.shape[0]
    assert all(inc[:, j].sum() == q + 1 for j in range(n))
    N = inc.astype(int)
    assert np.array_equal(N @ N.T, q * np.eye(n, dtype=int) + np.ones((n, n), dtype=int))
    pts, lines = list(range(n)), list(range(n))
    theta_family = [{i for i in pts if not inc[i, j]} for j in lines]          # subsets of points
    omega_family = [{j for j in lines if not inc[i, j]} for i in pts]          # subsets of lines
    vc_t, w_t = vc_dim(theta_family, pts)
    vc_o, w_o = vc_dim(omega_family, lines)
    vc_o0, w_o0 = vc_dim(omega_family + [set()], lines)
    vc_t0, _ = vc_dim(theta_family + [set()], pts)
    print(f"q={q} n={n}: VC(theta-sections)={vc_t}; VC(omega-sections, omega in Z)={vc_o}; "
          f"VC(omega-sections incl. empty set from omega notin Z)={vc_o0} witness lines={w_o0}")
    if w_o0 is not None and len(w_o0) == 3:
        a, b, c = w_o0
        conc = any(inc[i, a] and inc[i, b] and inc[i, c] for i in pts)
        print(f"      witness triple of lines concurrent? {conc}")
    print(f"      (for comparison: theta-family with an empty set added would have VC={vc_t0})")
    # biclique bound: max |X'||Y''| with no incidences, by brute force over X' (q <= 3)
    if n <= 13:
        best = 0
        for mask in range(1, 2 ** n):
            Xp = [i for i in range(n) if mask >> i & 1]
            Ypp = [j for j in range(n) if not inc[Xp, j].any()]
            best = max(best, len(Xp) * len(Ypp))
        print(f"      max |X'||Y''| (incidence-free) = {best}  <=  q n^2/(q+1)^2 = {q*n*n/(q+1)**2:.3f}")
