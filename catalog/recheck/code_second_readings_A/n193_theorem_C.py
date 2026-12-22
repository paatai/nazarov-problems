# Curated by Paata Ivanisvili
"""N193, Theorem C of audit_extension_B.md: independent check (second reading).

Difference from limits.py: the row functions G_t = h exp(E tau), L_t = B exp(E tau) are not obtained from a recursion for
polynomials but from the law of a type at time tau: every uncoloured neighbour is coloured before tau with probability 1-x,
x = exp(-tau), with a uniform colour, and the vertex is still uncoloured iff its list has at least two colours left:
   G_(a,c) = sum_j C(a,j) x^j (1-x)^(a-j) sum_(c'>=2) P(a-j uniform colours remove exactly c-c' colours of the list) h(j,c').
Suprema over the intervals [m D,(m+1) D]: end points plus D^2/8 times a bound for the second derivative (same formula with h E^2,
h E^3).  Floating point; every bound is enlarged by 1e-9 (the rounding errors are below 1e-11).
Output: s_1 with phi < 0, and a lower bound for B/S before s_1.
"""
import sys
import numpy as np
from math import comb

SL = 1e-9


def data(d, k):
    types = [(a, c) for a in range(0, d + 1) for c in range(2, k + 1)]
    idx = {t: i for i, t in enumerate(types)}
    n = len(types)
    E = np.zeros((n, n))                       # E e_t = column t
    for (a, c), i in idx.items():
        if a == 0:
            continue
        E[i, i] -= a
        if c < k:
            E[idx[(a - 1, c)], i] += a * (k - c) / k
        if c >= 3:
            E[idx[(a - 1, c - 1)], i] += a * c / k
    h = np.array([a - (2 / k) * a * (a - 1) * (c == 2) for a, c in types], float)
    B = np.array([a * (a - 2) for a, c in types], float)
    # Q[m][c][c'] = P(m uniform colours leave c' of the c colours of a list)
    Q = np.zeros((d + 1, k + 1, k + 1))
    Q[0] = np.eye(k + 1)
    for m in range(d):
        for c in range(k + 1):
            for c2 in range(k + 1):
                Q[m + 1][c][c2] = Q[m][c][c2] * (k - c2) / k + (Q[m][c][c2 + 1] * (c2 + 1) / k if c2 < k else 0)
    return types, idx, E, h, B, Q


def rowfun(types, idx, Q, row, xs):
    """array [t][point] of row * exp(E tau) e_t"""
    out = np.zeros((len(types), len(xs)))
    for (a, c), i in idx.items():
        for j in range(a + 1):
            w = comb(a, j) * xs ** j * (1 - xs) ** (a - j)
            v = sum(Q[a - j][c][c2] * row[idx[(j, c2)]] for c2 in range(2, c + 1))
            out[i] += w * v
    return out


def sup_on_cells(types, idx, Q, E, row, xs, D):
    """upper bounds of row exp(E tau) e_t on the cells"""
    f = rowfun(types, idx, Q, row, xs)
    f2 = rowfun(types, idx, Q, row @ E @ E, xs)
    m3 = np.abs(row @ E @ E @ E).max()
    second = np.maximum(np.abs(f2[:, :-1]), np.abs(f2[:, 1:])) + D * m3
    return np.maximum(f[:, :-1], f[:, 1:]) + D * D / 8 * second + SL


def run(d, k, D=1e-3, smax=1.3, reachable=True):
    """reachable=True: only types (a,c) that occur after exposures from (d,k), that is a <= d-(k-c)"""
    types, idx, E, h, B, Q = data(d, k)
    # consistency: S(Ez) = -2 S(z) + h(z)
    S = np.array([a for a, c in types], float)
    assert np.abs(S @ E + 2 * S - h).max() < 1e-12
    M = int(round(smax / D))
    xs = np.exp(-D * np.arange(M + 1))
    use = [i for i, (a, c) in enumerate(types) if a >= 1 and (not reachable or a <= d - (k - c))]
    a = S[use][:, None]
    i0 = idx[(d, k)]
    K = np.maximum(sup_on_cells(types, idx, Q, E, -h, xs, D)[use] / a, 0).max(axis=0)
    Lam = np.maximum(sup_on_cells(types, idx, Q, E, B, xs, D)[use] / a, 0).max(axis=0)
    G0 = sup_on_cells(types, idx, Q, E, h, xs, D)[i0]
    L0 = -sup_on_cells(types, idx, Q, E, -B, xs, D)[i0]
    K2 = np.concatenate(([K[0]], np.maximum(K[:-1], K[1:])))
    Lam2 = np.concatenate(([Lam[0]], np.maximum(Lam[:-1], Lam[1:])))
    phi = np.zeros(M)
    c = np.inf
    for i in range(M):
        A = G0[i] + D * float(np.dot(K2[i:0:-1], phi[:i])) + SL
        m = max(0.0, A / (1 - D * K[0])) + SL
        if A + D * K[0] * m < 0:
            return i * D, c
        phi[i] = m
        b = L0[i] - D * float(np.dot(Lam2[i::-1], phi[:i + 1])) - SL
        c = min(c, b / (d * np.exp(-2 * i * D)))
        if c <= 0:
            return None, c
    return None, c


if __name__ == "__main__":
    tab = {(5, 3): (.247, 2.27), (7, 4): (.733, 1.61), (8, 4): (.398, 3.46), (9, 4): (.274, 4.88), (10, 5): (.918, 1.00),
           (11, 5): (.555, 3.30), (12, 5): (.419, 4.99), (13, 5): (.336, 6.48), (14, 5): (.279, 7.85), (14, 6): (.765, 1.31),
           (15, 6): (.580, 3.47), (16, 6): (.476, 5.28), (17, 6): (.404, 6.90), (18, 6): (.352, 8.39), (19, 6): (.310, 9.81),
           (19, 7): (.648, 2.08)}
    for (d, k), (s1, c1) in tab.items():
        for D in (1e-3, 2.5e-4):
            s, c = run(d, k, D)
            print("(%d,%d) step %.5f: s_1 = %s, B/S >= %.4f   [report: %.3f, %.2f]"
                  % (d, k, D, "none" if s is None else "%.4f" % s, c, s1, c1), flush=True)
    print("the same with all types (also those that cannot occur), step 0.001:")
    for (d, k) in tab:
        s, c = run(d, k, 1e-3, reachable=False)
        print("   (%d,%d): s_1 = %s, B/S >= %.4f" % (d, k, "none" if s is None else "%.4f" % s, c), flush=True)
    # pairs for which condition (H) holds: the method must not exclude them
    for (d, k) in ((4, 3), (6, 4), (9, 5), (13, 6), (16, 7), (17, 7), (18, 7)):
        s, c = run(d, k, 1e-3)
        print("(%d,%d): s_1 = %s, bound for B/S %.3f" % (d, k, s, c), flush=True)
