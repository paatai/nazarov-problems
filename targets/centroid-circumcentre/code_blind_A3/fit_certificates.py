# Curated by Paata Ivanisvili
"""N121 A3: search for polynomial certificates by a cone program (floating point, NOT part of the proof; the proof is verify_certificates.py).
Fields on the unit ball, x = (t, z), R = |z|, w = R^2:  alpha(t,w), beta = beta1(t,w) v + bb(t,w) z, multipliers lam1, lam2 >= 0.
Wanted for all unit q with s1^2 <= <q,v>^2 <= s2^2:  <q, D beta q> - d alpha - x.grad alpha >= t - gamma,  alpha >= |beta|."""
import json, sys
from math import comb
import numpy as np, cvxpy as cp
from numpy.polynomial import chebyshev as C


def mons(D): return [(i, j) for i in range(D + 1) for j in range((D - i) // 2 + 1)]
def feat(t, w, ms):                                            # basis T_i(t) T_j(2w-1), Chebyshev polynomials
    N = max(max(i, j) for i, j in ms) + 1; e = np.eye(N); y = 2 * w - 1; A = [C.chebval(t, e[i]) for i in range(N)]; B = [C.chebval(y, e[i]) for i in range(N)]
    dA = [C.chebval(t, C.chebder(e[i])) if i else 0 * t for i in range(N)]; dB = [2 * C.chebval(y, C.chebder(e[i])) if i else 0 * t for i in range(N)]
    return np.array([A[i] * B[j] for i, j in ms]).T, np.array([dA[i] * B[j] for i, j in ms]).T, np.array([A[i] * dB[j] for i, j in ms]).T


def monomial(cs, ms):                                          # exact conversion of integer Chebyshev coefficients to monomials t^i w^j
    N = max(max(i, j) for i, j in ms) + 1; T = [[1], [0, 1]]
    while len(T) < N: a = [0] + [2 * x for x in T[-1]]; T.append([x - (T[-2][k] if k < len(T[-2]) else 0) for k, x in enumerate(a)])
    S = []
    for p in T[:N]:                                            # p(2w-1)
        q = [0] * len(p)
        for k, c in enumerate(p):
            for l in range(k + 1): q[l] += c * comb(k, l) * 2 ** l * (-1) ** (k - l)
        S.append(q)
    r = {}
    for c, (i, j) in zip(cs, ms):
        for k, x in enumerate(T[i]):
            for l, y in enumerate(S[j]):
                if x and y: r[k, l] = r.get((k, l), 0) + c * x * y
    return r


def fields(d, gamma, s1sq, s2sq, t, w, ms, c):
    V, Vt, Vw = feat(t, w, ms); a, b1, bb, l1, l2 = c; al = V @ a; L1, L2 = V @ l1, V @ l2; R = np.sqrt(w)
    base = -d * al - t * (Vt @ a) - 2 * w * (Vw @ a) - t + gamma + s1sq * L1 - s2sq * L2; P = Vt @ b1 - L1 + L2; X = R * (2 * Vw @ b1 + Vt @ bb); W = V @ bb; Y = W + 2 * w * (Vw @ bb)
    return [al - np.hypot(V @ b1, R * W), W + base, P + Y + 2 * base - np.hypot(P - Y, X), L1, L2]


def polar(r, nf): return np.array([(x * np.cos(f), (x * np.sin(f)) ** 2) for x in r for f in np.linspace(0, np.pi, nf + 1)]).T
def fit(d, gamma, s1sq, s2sq, D, rounds=6):
    """maximize the common margin on a sample; then add the points of a fine grid where the margin is too small, and repeat"""
    ms = mons(D); n = len(ms); t, w = np.hstack([polar(np.sin(np.linspace(0, np.pi / 2, 13)), 24), polar([1.], 60)]); tf, wf = polar(np.linspace(0, 1, 121), 360); best = (-1, None)
    for rd in range(rounds):
        V, Vt, Vw = feat(t, w, ms); R = np.sqrt(w); a, b1, bb, l1, l2 = (cp.Variable(n) for _ in range(5)); dl = cp.Variable(); two = s2sq < 1
        al = V @ a; L1 = V @ l1; L2 = V @ l2 if two else np.zeros(len(t)); E = cp.multiply(t, Vt @ a) + cp.multiply(2 * w, Vw @ a)
        base = -d * al - E - t + gamma + s1sq * L1 - s2sq * L2; P = Vt @ b1 - L1 + L2; X = cp.multiply(R, 2 * Vw @ b1 + Vt @ bb); W = V @ bb; Y = W + cp.multiply(2 * w, Vw @ bb)
        con = [cp.SOC(al - dl, cp.vstack([V @ b1, cp.multiply(R, W)]), axis=0), W + base >= dl, cp.SOC(P + Y + 2 * base - 2 * dl, cp.vstack([P - Y, X]), axis=0), L1 >= dl] + ([L2 >= dl] if two else [])
        if rd == 0:
            cp.Problem(cp.Maximize(dl), con).solve(solver=cp.CLARABEL); top = float(dl.value); print('     largest margin on the first sample %.5f' % top, flush=True)
            if top <= 0: return top, ms, None
            wt = np.array([(1 + i + 2 * j) ** 2 for i, j in ms])
        cp.Problem(cp.Minimize(sum(cp.sum_squares(cp.multiply(wt, x)) for x in ((a, b1, bb, l1, l2) if two else (a, b1, bb, l1)))), con + [dl >= .6 * top]).solve(solver=cp.CLARABEL); c = [a.value, b1.value, bb.value, l1.value, l2.value if two else np.zeros(n)]
        v = fields(d, gamma, s1sq, s2sq, tf, wf, ms, c); v = v if two else v[:4]; m = min(x.min() for x in v); print('     round', rd, 'points', len(t), 'margin on the sample %.5f, on the fine grid %.5f' % (dl.value, m), flush=True)
        if m > best[0]: best = (m, c)
        if m > .5 * dl.value: break
        add = set()
        for x in v:
            g = x.reshape(121, 361); G = np.pad(g, 1, constant_values=np.inf); loc = np.all([g <= G[1 + i:122 + i, 1 + j:362 + j] for i in (-1, 0, 1) for j in (-1, 0, 1)], axis=0) & (g < .9 * dl.value); add |= set(np.nonzero(loc.ravel())[0][:120])
        k = np.array(sorted(add)); t = np.concatenate([t, tf[k]]); w = np.concatenate([w, wf[k]])
    return best[0], ms, best[1]


if __name__ == '__main__':
    jobs = json.loads(sys.argv[1]); out = sys.argv[2]; res = []
    for d, g_num, g_den, s1sq, s2sq, D in jobs:                   # s1sq, s2sq as [num, den]
        m, ms, cs = fit(d, g_num / g_den, s1sq[0] / s1sq[1], s2sq[0] / s2sq[1], D); print('d', d, 'gamma', g_num / g_den, 's^2 in', s1sq, s2sq, 'degree', D, 'margin %.5f' % m, flush=True)
        if m > 0:
            polys = [monomial([int(round(x * 2 ** 30)) for x in c], ms) for c in cs]; keys = sorted(set().union(*polys)); res.append(dict(d=d, gamma=[g_num, g_den], s1sq=s1sq, s2sq=s2sq, mons=keys, den_log2=30, coeff=[[p.get(k, 0) for k in keys] for p in polys]))
    json.dump(res, open(out, 'w'))
