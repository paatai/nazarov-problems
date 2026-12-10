"""Hostile audit B (evidence only): adversarial search for the quadratic-remainder ratio of Lemma 3.1 / Lemma 4.1,
    R(g) = E D_w(w+g) / E Q_p(g'),   w = a + Z,  E g = E g' = 0,
over piecewise-linear g (g' piecewise constant on N cells of [-Lx, Lx], g' = 0 outside), several a and delta.
Lemma 4.1 claims R <= 0.79 for delta <= 1e-6 and eps = E Q_p(g') <= 399; Lemma 3.1 claims limsup R <= 1/2 as delta -> 0.
Stable evaluation: Q_p(v) by Taylor series for |v| < 1e-3; D_w(w+g) = |w|^p Q_p(g/w).
Also: explicit spike families g' = lam*(1_[x0,x0+l] - mean) with lam up to 1e8.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm
import sys, time

def Qp(v, p):
    v = np.asarray(v, dtype=float)
    out = np.empty_like(v)
    s = np.abs(v) < 1e-3
    vs = v[s]
    # |1+v|^p - 1 - p v = sum_{k>=2} binom(p,k) v^k
    b2 = p * (p - 1) / 2; b3 = b2 * (p - 2) / 3; b4 = b3 * (p - 3) / 4; b5 = b4 * (p - 4) / 5
    out[s] = vs * vs * (b2 + vs * (b3 + vs * (b4 + vs * b5)))
    vb = v[~s]
    out[~s] = np.abs(1 + vb) ** p - 1 - p * vb
    return out

def dQp(v, p):
    return p * (np.abs(1 + v) ** (p - 1) * np.sign(1 + v) - 1)

def F(y, p):
    return np.abs(y) ** (p - 1) * np.sign(y)

def setup(N=360, Lx=7.0, nq=6):
    edges = np.linspace(-Lx, Lx, N + 1)
    gam = np.diff(norm.cdf(edges))
    gl, gw = np.polynomial.legendre.leggauss(nq)
    mid = 0.5 * (edges[1:] + edges[:-1]); hh = np.diff(edges)
    X = (mid[:, None] + 0.5 * hh[:, None] * gl[None, :]).ravel()
    Wt = (0.5 * hh[:, None] * gw[None, :] * np.exp(-(mid[:, None] + 0.5 * hh[:, None] * gl[None, :]) ** 2 / 2) / np.sqrt(2 * np.pi)).ravel()
    # tails |x| > Lx: g constant; integrate with a few Gauss-Laguerre-like nodes via simple Gauss-Legendre on [Lx, Lx+6]
    tl = np.linspace(Lx, Lx + 6, 61); tm = 0.5 * (tl[1:] + tl[:-1]); th = np.diff(tl)
    Xt = np.concatenate([(tm[:, None] + 0.5 * th[:, None] * gl[None, :]).ravel()])
    Wtt = (0.5 * th[:, None] * gw[None, :]).ravel() * np.exp(-Xt ** 2 / 2) / np.sqrt(2 * np.pi)
    Xall = np.concatenate([X, Xt, -Xt]); Wall = np.concatenate([Wt, Wtt, Wtt])
    # M[node, j] = signed length of [0, x_node] intersect cell j
    lo = edges[:-1][None, :]; hi = edges[1:][None, :]; x = Xall[:, None]
    pos = np.where(x > 0, np.clip(np.minimum(x, hi) - np.maximum(lo, 0.0), 0, None), 0.0)
    neg = np.where(x < 0, -np.clip(np.minimum(0.0, hi) - np.maximum(x, lo), 0, None), 0.0)
    M = pos + neg
    K = M - np.outer(np.ones(len(Xall)), Wall @ M) / Wall.sum()
    P = np.eye(N) - np.outer(np.ones(N), gam) / gam.sum()
    KP = K @ P
    return dict(edges=edges, gam=gam, X=Xall, W=Wall, KP=KP, P=P, N=N)

def ratio_and_grad(c, S, a, p):
    cp = S['P'] @ c
    eps = S['gam'] @ Qp(cp, p)
    g = S['KP'] @ c
    w = a + S['X']
    with np.errstate(divide='ignore', invalid='ignore'):
        D = np.where(w != 0, np.abs(w) ** p * Qp(g / np.where(w != 0, w, 1), p), np.abs(g) ** p)
    ED = S['W'] @ D
    dED_dg = S['W'] * p * (F(w + g, p) - F(w, p))
    gED = S['KP'].T @ dED_dg
    geps = S['P'].T @ (S['gam'] * dQp(cp, p))
    R = ED / eps
    return R, (gED - R * geps) / eps, eps

def search(delta, a, amp, S, seed, maxiter=300):
    p = 2 - delta
    rng = np.random.default_rng(seed)
    N = S['N']
    xm = 0.5 * (S['edges'][1:] + S['edges'][:-1])
    kind = seed % 3
    if kind == 0:
        c0 = amp * (xm ** 2 - 1) / 3 + 0.1 * amp * rng.standard_normal(N)   # ~ h_2 derivative direction (2x) -> use x
        c0 = amp * xm + 0.2 * amp * rng.standard_normal(N)
    elif kind == 1:
        c0 = amp * rng.standard_normal(N)
    else:
        c0 = np.zeros(N); j = rng.integers(N // 3, 2 * N // 3); c0[j:j + 2] = amp * 50; c0 += 0.05 * amp * rng.standard_normal(N)
    f = lambda c: tuple(-v if i < 2 else None for i, v in enumerate(ratio_and_grad(c, S, a, p)[:2]))
    res = minimize(lambda c: -ratio_and_grad(c, S, a, p)[0], c0, jac=lambda c: -ratio_and_grad(c, S, a, p)[1],
                   method='L-BFGS-B', options=dict(maxiter=maxiter))
    R, _, eps = ratio_and_grad(res.x, S, a, p)
    return R, eps, res.x

if __name__ == '__main__':
    S = setup()
    t0 = time.time()
    xm = 0.5 * (S['edges'][1:] + S['edges'][:-1])
    for d in [1e-9, 0.1]:
        R, _, eps = ratio_and_grad(0.01 * xm, S, 0.7, 2 - d)
        print(f"self-test g' ~ 0.01 x (g ~ multiple of h_2), delta={d:g}: R = {R:.6f} (p=2 value 1/2), eps = {eps:.3e}")
    print("Adversarial search, R = E D_w(w+g)/E Q_p(g'), piecewise-linear g on [-7,7] (360 cells)")
    for delta in [0.3, 0.1, 1e-2, 1e-3, 1e-6]:
        best = (0, None)
        for a in [0.0, 0.5, 1.5, 4.0]:
            for amp in [0.05, 1.0, 5.0]:
                for seed in range(3):
                    R, eps, c = search(delta, a, amp, S, seed)
                    if R > best[0]:
                        best = (R, (a, amp, seed, eps))
        print(f"delta={delta:g}: max R found = {best[0]:.6f} at (a, amp, seed, eps) = {best[1]}  [{time.time()-t0:.0f}s]", flush=True)
    # explicit spike families: g' = lam (1_[x0,x0+l] - mean), l = J/lam
    print("Spike families g' = lam*(1_[x0,x0+l]-mean), l = J/lam (approximate steps of height J):")
    for delta in [0.1, 1e-6]:
        p = 2 - delta
        for J in [0.5, 3.0]:
            for x0 in [0.0, 1.5]:
                row = []
                for lam in [1e1, 1e2, 1e4, 1e6, 1e8]:
                    l = J / lam
                    edges = np.unique(np.concatenate([S['edges'], [x0, x0 + l]]))
                    # direct evaluation on a refined grid
                    xs = np.concatenate([np.linspace(-9, x0, 4001), np.linspace(x0, x0 + l, 201)[1:], np.linspace(x0 + l, 9, 4001)[1:]])
                    gp = np.where((xs > x0) & (xs <= x0 + l), lam, 0.0)
                    m = lam * (norm.cdf(x0 + l) - norm.cdf(x0))
                    # g(x) = int_0^x (gp - m): piecewise linear, exact antiderivative
                    G = np.where(xs >= 0, 1, -1) * 0  # placeholder
                    seg = np.clip(np.minimum(xs, x0 + l) - x0, 0, l) * lam - m * xs
                    seg0 = (np.clip(np.minimum(0, x0 + l) - x0, 0, l)) * lam
                    G = seg - seg0
                    ph = np.exp(-xs ** 2 / 2) / np.sqrt(2 * np.pi)
                    wq = np.gradient(xs) * ph
                    G = G - (wq @ G) / wq.sum()
                    w = 0.3 + xs
                    D = np.abs(w) ** p * Qp(G / w, p)
                    ED = wq @ D
                    eps = (norm.cdf(x0 + l) - norm.cdf(x0)) * Qp(np.array([lam - m]), p)[0] + (1 - (norm.cdf(x0 + l) - norm.cdf(x0))) * Qp(np.array([-m]), p)[0]
                    row.append(f"lam={lam:.0e}: eps={eps:.3e} R={ED / eps:.4f}")
                print(f"  delta={delta:g} J={J} x0={x0}: " + "; ".join(row), flush=True)
