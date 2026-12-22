# Curated by Paata Ivanisvili
# Part (4) of the check: norms for the weight of Theorem S (c), with the matrix code of code_audit_A/hilbert_one_weight.py
# (independent of code_second_check/).  Piecewise constant functions on [0,1), so all numbers for H are lower bounds.
# Also: the quotient |A_S| / ([w]_{A_2}^{1/4} |H|), which part (b) bounds from above, for other profiles of the same tree.
import numpy as np
from scipy.optimize import brentq


def tree(N):
    lev = [[(0.0, 1.0)]]
    for k in range(N): lev.append([c for p, l in lev[-1] for c in ((p + l / 4, l / 16), (p + 3 * l / 4, l / 16))])
    return lev


def pair_matrix(x, L):
    d = x[:, None] - x[None]; mx = np.maximum(L[:, None], L[None]); far = np.abs(d) > 20 * mx
    with np.errstate(divide='ignore', invalid='ignore'):
        F = L[:, None] * L[None] / d * (1 + (L[:, None]**2 + L[None]**2) / (12 * d**2))
        g = lambda t: np.where(np.abs(t) > 0, t * np.log(np.maximum(np.abs(t), 1e-300)), 0.0)
        s = mx; A = L[:, None] / 2 / s; B = L[None] / 2 / s; D = d / s
        E = s * (g(D + A + B) - g(D - A + B) - g(D + A - B) + g(D - A - B))
    return np.where(far, F, E)


def run(N, tau, tauJ, sub=3):
    """sigma = 8^N on C_N, tau[k] 8^k on Z_I minus J_I, tauJ[k] 8^k on J_I (I in C_k)"""
    eta = 1 / (32 * N**.5); lev = tree(N); T = np.array(lev[N]); xT = T[:, 0] + T[:, 1] / 2; lT = T[0, 1]
    H = lambda x: 8.0**N * np.sum(np.log(np.abs((x - xT + lT / 2) / (x - xT - lT / 2))))
    P = [(p, l, 8.0**N, 8.0**N, 0, 0) for p, l in lev[N]]                     # start, length, sigma, gamma, rho, lambda
    for k in range(N):
        s = 8.0**k
        for p, l in lev[k]:
            z = brentq(H, p + 3 * l / 8, p + 5 * l / 8, xtol=1e-17, rtol=1e-15); h = eta * l
            for a, b in ((p, p + l / 4), (p + 5 * l / 16, z - h), (z + h, p + 3 * l / 4), (p + 13 * l / 16, p + l)): P.append((a, b - a, s * tau[k], 0, s, 0))
            P.append((z - h, 2 * h, s * tauJ[k], 0, s, 1 / (eta * s)))
    P.sort(); P = np.array(P); X = np.concatenate([P[:, 0], [1.0]])
    S = np.concatenate([[0], np.cumsum(P[:, 1] * P[:, 2])]); W = np.concatenate([[0], np.cumsum(P[:, 1] / P[:, 2])]); A2 = 0
    for i in range(len(P)): A2 = max(A2, np.max((S[i + 1:] - S[i]) * (W[i + 1:] - W[i]) / (X[i + 1:] - X[i])**2))
    L = np.repeat(P[:, 1] / sub, sub); x = np.repeat(P[:, 0], sub) + (np.tile(np.arange(sub), len(P)) + .5) * L
    B = pair_matrix(x, L) / np.sqrt(L[:, None] * L[None]); r = lambda c: np.repeat(P[:, c], sub)
    nrm = lambda s, w: np.linalg.norm(B * np.sqrt(w)[:, None] * np.sqrt(s)[None], 2)
    nH, nrl, ngl = nrm(r(2), 1 / r(2)), nrm(r(4), r(5)), nrm(r(3), r(5))
    mid = P[:, 0] + P[:, 1] / 2; F = np.zeros(len(P))
    for k in range(N):
        for p, l in lev[k]:
            i = (mid > p) & (mid < p + l); F += i * np.sum(P[i, 1] * P[i, 2]) / l
    return A2, nH, np.sqrt(np.sum(F**2 * P[:, 1] / P[:, 2]) / S[-1]), nrl, ngl


print("weight of (c):  N   [w]/N^2   |H|/N   |A_S|/N^1.5   |H: rho->lambda|/N^.5   |H: gamma->lambda|   |A_S|/([w]^.25 |H|)")
for N in range(1, 8):
    e = 1 / (32 * N**.5); a = run(N, [1 / N] * N, [e / N**2] * N)
    print("               %2d   %7.3f  %6.3f   %7.3f       %8.3f              %8.3f              %7.4f" % (N, a[0] / N**2, a[1] / N, a[2] / N**1.5, a[3] / N**.5, a[4], a[2] / a[0]**.25 / a[1]))
print("other profiles, N = 5: sigma = tau 8^k on Z_I, tau_J 8^k on J_I; last column = |A_S|/([w]^.25 |H|)")
rng = np.random.default_rng(5); best = 0
for t in range(40):
    N = 5; tau = np.exp(rng.uniform(-4, 0.5, N)) if t % 2 else [np.exp(rng.uniform(-4, 0.5))] * N
    tj = np.array(tau) * np.exp(rng.uniform(-9, 0, N) if t % 4 > 1 else rng.uniform(-9, 0))
    a = run(N, tau, tj, 2); best = max(best, a[2] / a[0]**.25 / a[1])
print("   largest quotient over 40 profiles: %.4f" % best)
