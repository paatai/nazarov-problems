# Curated by Paata Ivanisvili
# Auditor's supplement B: the Hilbert transform ALONE on ONE weight.
# Tree of dyadic intervals: I=[p,p+l) has the children [p+l/4,p+5l/16), [p+3l/4,p+13l/16); N generations; b=8.
# sigma = 8^N on the last generation (the measure gamma), 8^k/kap on Z_I outside J_I, 8^k*eta/kap1 on J_I,
# J_I = interval of length 2 eta |I| around the zero of H(gamma) in the middle of I; w=1/sigma.
# Printed: [w]_{A_2}; norm of H on L^2(w) (Galerkin, piecewise constant functions); testing constants of the
# sparse operator over all tree intervals and of the maximal function over tree intervals.
import numpy as np
from scipy.optimize import brentq


def tree(N):
    lev = [[(0.0, 1.0)]]
    for k in range(N): lev.append([c for p, l in lev[-1] for c in ((p + l / 4, l / 16), (p + 3 * l / 4, l / 16))])
    return lev


def pair_matrix(x, L):
    # int_{I_l} int_{I_k} dy dx/(x-y); far pairs by expansion, near pairs exactly
    d = x[:, None] - x[None]; mx = np.maximum(L[:, None], L[None]); far = np.abs(d) > 20 * mx
    with np.errstate(divide='ignore', invalid='ignore'):
        F = L[:, None] * L[None] / d * (1 + (L[:, None]**2 + L[None]**2) / (12 * d**2))
        g = lambda t: np.where(np.abs(t) > 0, t * np.log(np.maximum(np.abs(t), 1e-300)), 0.0)
        s = mx; A = L[:, None] / 2 / s; B = L[None] / 2 / s; D = d / s      # scale out the size
        E = s * (g(D + A + B) - g(D - A + B) - g(D + A - B) + g(D - A - B))
    return np.where(far, F, E)


def run(N, kap, kap1, eta, sub=3):
    lev = tree(N); T = np.array(lev[N]); xT = T[:, 0] + T[:, 1] / 2; lT = T[0, 1]; d = 8.0**N
    H = lambda x: d * np.sum(np.log(np.abs((x - xT + lT / 2) / (x - xT - lT / 2))))
    P = [(p, l, d, 0) for p, l in lev[N]]
    for k in range(N):
        for p, l in lev[k]:
            z = brentq(H, p + 3 * l / 8, p + 5 * l / 8, xtol=1e-17, rtol=1e-15); s = 8.0**k; h = eta * l
            P += [(p, l / 4, s / kap, 1), (p + 5 * l / 16, z - h - p - 5 * l / 16, s / kap, 1), (z - h, 2 * h, s * eta / kap1, 2),
                  (z + h, p + 3 * l / 4 - z - h, s / kap, 1), (p + 13 * l / 16, 3 * l / 16, s / kap, 1)]
    P.sort(); P = np.array(P); S = np.concatenate([[0], np.cumsum(P[:, 1] * P[:, 2])]); W = np.concatenate([[0], np.cumsum(P[:, 1] / P[:, 2])])
    X = np.concatenate([P[:, 0], [1.0]]); A2 = 0
    for i in range(len(P)):
        D = X[i + 1:] - X[i]; A2 = max(A2, np.max((S[i + 1:] - S[i]) * (W[i + 1:] - W[i]) / D**2))
    L = np.repeat(P[:, 1] / sub, sub); x = np.repeat(P[:, 0], sub) + (np.tile(np.arange(sub), len(P)) + .5) * L
    sg = np.repeat(P[:, 2], sub); B = pair_matrix(x, L) / np.sqrt(L[:, None] * L[None])
    n = np.linalg.norm(B * np.sqrt(1 / sg)[:, None] * np.sqrt(sg)[None], 2)
    ty = np.repeat(P[:, 3], sub); gen = np.round(np.log(np.where(ty == 2, sg / eta * kap1, 1)) / np.log(8))
    lam = np.where(ty == 2, 8.0**-gen / eta, 0); n2 = np.linalg.norm(B * np.sqrt(lam)[:, None] * np.sqrt(sg * (ty == 0))[None], 2)
    mid = P[:, 0] + P[:, 1] / 2; F = np.zeros(len(P)); Mx = np.zeros(len(P))
    for k in range(N + 1):
        for p, l in lev[k]:
            i = (mid > p) & (mid < p + l); av = np.sum(P[i, 1] * P[i, 2]) / l; F += i * av; Mx = np.maximum(Mx, i * av)
    tot = S[-1]; wt = P[:, 1] / P[:, 2]
    return A2, n, n2, np.sqrt(np.sum(F**2 * wt) / tot), np.sqrt(np.sum(Mx**2 * wt) / tot)


for name, ek, ek1 in (("kap=N^2, kap1=N^3 (parameters of the proof)", 2, 3), ("kap=N, kap1=N^2", 1, 2)):
    print(name); print("  N   [w]_A2/kap1   |H|^2/kap1   sparse^2/(kap1 N)   M^2/(kap1 N)   sparse/|H|   M/|H|   two-weight |H: gamma->lambda|")
    for N in range(2, 8):
        k1 = float(N**ek1); r = run(N, float(N**ek), k1, 1 / (16 * N**.5) if N >= 4 else 1 / 32)
        print("  %d   %8.3f   %8.3f   %8.3f   %14.3f   %10.3f %9.3f   %10.3f" % (N, r[0] / k1, r[1]**2 / k1, r[3]**2 / k1 / N, r[4]**2 / k1 / N, r[3] / r[1], r[4] / r[1], r[2]))
