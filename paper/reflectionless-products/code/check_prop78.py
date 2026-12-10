"""Sanity check of the algebra in Proposition 7.8 of constructor_G.md (any finite atomic measure; no reflectionless property needed).

Checks, for random atoms on both sides of 0:
  (7.2)  Q_nu(g_+) = A(nu^+) - 2 C_R,
  (7.3)  Q_nu(g_-) = -A(check nu^-) + 2 C'_R,
  A_1 <= 0, and |A_2| <= C_0 S eps(R) with eps(R) = N(2R) T(R) + R^{-beta} N(3R)^2.
"""
import numpy as np

rng = np.random.default_rng(7)


def k(x, beta):
    return np.sign(x) * np.abs(np.where(x == 0, 1.0, x)) ** (-beta) * (x != 0)


def psi(t, S, R):
    t = np.asarray(t, dtype=float)
    out = np.where(t <= R, np.minimum(t, S), S * (2 - t / R))
    out = np.where(t >= 2 * R, 0.0, out)
    return np.where(t <= 0, 0.0, out)


def Q(pts, w, g, beta):
    T, Tau = np.meshgrid(pts, pts, indexing="ij")
    W = np.outer(w, w)
    return np.sum(W * k(T - Tau, beta) * (g(Tau) - g(T)))


def A(pts, w, S, R, beta, region=None):
    T, Tau = np.meshgrid(pts, pts, indexing="ij")
    W = np.outer(w, w)
    I = W * k(T - Tau, beta) * (psi(Tau, S, R) - psi(T, S, R))
    if region == 1:
        I = I * ((T <= R) & (Tau <= R))
    elif region == 2:
        I = I * ((T > R) | (Tau > R))
    return np.sum(I)


worst = 0.0
for trial in range(200):
    beta = rng.uniform(0.1, 0.95)
    n = rng.integers(3, 40)
    pts = rng.uniform(-60, 60, n)
    pts = np.append(pts, [0.0])
    w = rng.uniform(0.1, 2.0, n + 1)
    S = rng.uniform(0.3, 5.0)
    R = rng.uniform(2 * S, 40.0)
    gp = lambda t: psi(t, S, R)
    gm = lambda t: psi(-np.asarray(t, dtype=float), S, R)
    pos, neg = pts > 0, pts <= 0
    p_pos, w_pos = pts[pos], w[pos]
    p_neg, w_neg = -pts[pts < 0], w[pts < 0]
    Ap = A(p_pos, w_pos, S, R, beta)
    Am = A(p_neg, w_neg, S, R, beta)
    CR = sum(wi * wj * (ti + abs(tj)) ** (-beta) * psi(ti, S, R)
             for ti, wi in zip(p_pos, w_pos) for tj, wj in zip(pts[neg], w[neg]))
    CRp = sum(wi * wj * (abs(ti) + tj) ** (-beta) * psi(abs(ti), S, R)
              for ti, wi in zip(pts[pts < 0], w[pts < 0]) for tj, wj in zip(pts[pts >= 0], w[pts >= 0]))
    e1 = abs(Q(pts, w, gp, beta) - (Ap - 2 * CR))
    e2 = abs(Q(pts, w, gm, beta) - (-Am + 2 * CRp))
    a1 = max(A(p_pos, w_pos, S, R, beta, 1), A(p_neg, w_neg, S, R, beta, 1))
    N = lambda r: np.sum(w[np.abs(pts) <= r])
    Tt = np.sum(w[np.abs(pts) > R] * np.abs(pts[np.abs(pts) > R]) ** (-beta))
    eps = N(2 * R) * Tt + R ** (-beta) * N(3 * R) ** 2
    C0 = 2 * (2 ** beta + 2 * 3 ** beta + 1)
    a2 = max(abs(A(p_pos, w_pos, S, R, beta, 2)), abs(A(p_neg, w_neg, S, R, beta, 2)))
    ratio = a2 / (C0 * S * eps) if eps > 0 else 0.0
    worst = max(worst, ratio)
    if e1 > 1e-9 * (1 + abs(Ap)) or e2 > 1e-9 * (1 + abs(Am)) or a1 > 1e-12 or ratio > 1:
        print("FAIL", trial, e1, e2, a1, ratio)
print("200 trials done; max |A_2|/(C_0 S eps) =", round(worst, 4))
