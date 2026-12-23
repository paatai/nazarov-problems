# Curated by Paata Ivanisvili
"""Adversarial numerical tests (evidence only) of Theorem B (primal) and Theorem Q / A (dual); auditor's own code.

 (A) all real functions on {-1,1}^n, n = 2..NMAX: L-BFGS minimisation of
       R_p(f) = E|grad f|^p / (E|f|^p - |E f|^p)            for p in {4/3, 1.5, 1.8}   (theorem: >= 1)
     and maximisation of S_q(g) = (|E g|^q + E|T g|^q)/E|g|^q  for q in {4, 3}         (theorem: <= 1)
     "away": best value among end points that are not close to a multiple of one coordinate (or a constant for the dual).
 (B) near-extremal functions x_1 + eps h, 1 + eps h and c + x_1 + eps h: sign of the deficit.
 (C) functions of the Hamming weight, and functions of (x_1, Hamming weight of the others), n up to several hundred,
     with p = 4/3 and, as a control that the search does find violations when they exist, p = 1.05 and 1.1.
 (D) the Gaussian ratio in one variable (the limit n -> infinity).
"""
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln

rng = np.random.default_rng(20261221)
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 7


def pw(t, r):                                    # |t|^r, safe at 0
    return np.abs(t) ** r


class Cube:
    def __init__(self, n):
        self.n, self.N = n, 1 << n
        i = np.arange(self.N)
        self.flip = np.stack([i ^ (1 << j) for j in range(n)])
        self.X = np.stack([1 - 2 * ((i >> j) & 1) for j in range(n)]).astype(float)
        H = np.array([[1.0]])
        for _ in range(n):
            H = np.block([[H, H], [H, -H]])
        self.H = H
        lev = np.array([bin(k).count("1") for k in i], dtype=float)
        has = np.stack([(i >> j) & 1 for j in range(n)]).astype(float)
        self.mult = has / np.maximum(lev, 1)      # symbol of T_j

    def grad(self, f):
        return (f[None, :] - f[self.flip]) / 2

    def T(self, g):
        c = self.H @ g / self.N
        return (self.mult * c[None, :]) @ self.H

    def Tadj(self, V):                            # adjoint of T with respect to E
        c = V @ self.H / self.N
        return (self.mult * c).sum(axis=0) @ self.H


def Rp(f, Q, p):
    D = Q.grad(f)
    r2 = (D ** 2).sum(axis=0) + 1e-300
    A = (r2 ** (p / 2)).mean()
    m = f.mean()
    B = pw(f, p).mean() - abs(m) ** p
    w = r2 ** (p / 2 - 1)
    gA = p * ((w[None, :] * D) - (w[Q.flip] * D[np.arange(Q.n)[:, None], Q.flip])).sum(axis=0) / 2 / Q.N
    gB = p * (np.sign(f) * pw(f, p - 1) - np.sign(m) * abs(m) ** (p - 1)) / Q.N
    return A / B, gA / B - A * gB / B ** 2


def Sq(g, Q, q):
    V = Q.T(g)
    r2 = (V ** 2).sum(axis=0) + 1e-300
    m = g.mean()
    A = (r2 ** (q / 2)).mean() + abs(m) ** q
    B = pw(g, q).mean()
    gA = q * Q.Tadj((r2 ** (q / 2 - 1))[None, :] * V) / Q.N + q * np.sign(m) * abs(m) ** (q - 1) / Q.N
    gB = q * np.sign(g) * pw(g, q - 1) / Q.N
    return A / B, gA / B - A * gB / B ** 2


def check_gradients():
    Q = Cube(4)
    f, h = rng.standard_normal(16), rng.standard_normal(16)
    for fun, e in ((Rp, 4 / 3), (Rp, 1.7), (Sq, 4.0), (Sq, 2.7)):
        d = (fun(f + 1e-6 * h, Q, e)[0] - fun(f - 1e-6 * h, Q, e)[0]) / 2e-6
        assert abs(d - fun(f, Q, e)[1] @ h) < 1e-6 * (1 + abs(d))


def starts(Q, t):
    N, n, X = Q.N, Q.n, Q.X
    k = t % 9
    if k == 0:
        return rng.standard_normal(N)
    if k == 1:
        return rng.standard_t(1.3, size=N)
    if k == 2:
        return np.sign(rng.standard_normal(n) @ X + 0.4 * rng.standard_normal()) + 0.05 * rng.standard_normal(N)
    if k == 3:
        return np.tanh(3 * rng.random() * (X.sum(axis=0) / np.sqrt(n) - 0.7 * rng.standard_normal())) + 0.02 * rng.standard_normal(N)
    if k == 4:
        return X[0] + 10 ** rng.uniform(-3, 0.3) * rng.standard_normal(N)
    if k == 5:
        g = np.zeros(N)
        g[rng.integers(N, size=max(1, N // 8))] = rng.standard_normal(max(1, N // 8))
        return g + 1e-3 * rng.standard_normal(N)
    if k == 6:                                     # x_1 times / plus something concentrated on a subcube
        return X[0] * (1 + rng.standard_normal() * (1 + X[1]) / 2) + rng.standard_normal() * X[1] + 1e-2 * rng.standard_normal(N)
    if k == 7:                                     # boolean
        return np.where(rng.random(N) < rng.random(), 1.0, -1.0) + 1e-2 * rng.standard_normal(N)
    return rng.standard_normal() + X[0] + 10 ** rng.uniform(-2, 0) * (rng.standard_normal(n) @ X)


def dictator_share(f, Q, with_const):
    c = np.abs(Q.H @ f) / Q.N
    one = [c[1 << j] for j in range(Q.n)] + ([c[0]] if with_const else [])
    return max(one) / np.linalg.norm(c)


def partA():
    check_gradients()
    for n in range(2, NMAX + 1):
        Q = Cube(n)
        tries = {2: 90, 3: 90, 4: 90, 5: 72, 6: 45, 7: 27, 8: 18}[n]
        for p in (4 / 3, 1.5, 1.8):
            best, away = np.inf, np.inf
            for t in range(tries):
                r = minimize(Rp, starts(Q, t), args=(Q, p), jac=True, method="L-BFGS-B", options={"maxiter": 600})
                v = Rp(r.x, Q, p)[0]
                best = min(best, v)
                if dictator_share(r.x, Q, False) < 0.995:
                    away = min(away, v)
            print(f"(A) n={n} p={p:.4f}: min R_p found {best:.12f}   away from single coordinates {away:.6f}", flush=True)
        for q in (4.0, 3.0):
            best, away = 0, 0
            for t in range(tries):
                r = minimize(lambda g: tuple(-z for z in Sq(g, Q, q)), starts(Q, t), jac=True, method="L-BFGS-B", options={"maxiter": 600})
                v = Sq(r.x, Q, q)[0]
                best = max(best, v)
                if dictator_share(r.x, Q, True) < 0.995:
                    away = max(away, v)
            print(f"(A) n={n} q={q:.1f}: max S_q found {best:.12f}   away from constants and single coordinates {away:.6f}", flush=True)


def partB():
    worst = {}
    for n in range(2, 7):
        Q = Cube(n)
        for t in range(3000):
            h = [rng.standard_normal(Q.N), rng.standard_t(1.2, size=Q.N), Q.X[1] * rng.standard_normal() + rng.standard_normal(),
                 np.where(np.arange(Q.N) == rng.integers(Q.N), 1.0, 0.0), Q.X[0] * (Q.X[1] if n > 1 else 1) + rng.standard_normal() * Q.X[-1]][t % 5]
            h = h / np.abs(h).max()
            eps = 10 ** rng.uniform(-3, 0.3)
            for name, base in (("x1", Q.X[0]), ("1", np.ones(Q.N)), ("c+x1", 10 ** rng.uniform(-3, 1) + Q.X[0])):
                f = base + eps * h
                for p in (4 / 3, 1.6):
                    D2 = (Q.grad(f) ** 2).sum(axis=0)
                    d = (D2 ** (p / 2)).mean() - pw(f, p).mean() + abs(f.mean()) ** p
                    worst["primal", name, p] = min(worst.get(("primal", name, p), np.inf), d / eps ** 2)
                for q in (4.0, 2.7):
                    V2 = (Q.T(f) ** 2).sum(axis=0)
                    d = pw(f, q).mean() - (V2 ** (q / 2)).mean() - abs(f.mean()) ** q
                    worst["dual", name, q] = min(worst.get(("dual", name, q), np.inf), d / eps ** 2)
    for k, v in worst.items():
        print(f"(B) {k[0]:6s} base {k[1]:5s} exponent {k[2]:.4f}: smallest (deficit)/eps^2 over 15000 perturbations {v:.3e}   (rounding level about 1e-10)")


def weights(n, cut=11.0):
    k = np.arange(n + 1)
    lp = gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) - n * np.log(2)
    keep = np.abs(2 * k - n) <= cut * np.sqrt(n)
    return k[keep], np.exp(lp[keep])


def ratio_weight(F, k, w, n, p, extra):
    """extra = False: f = F(k).  extra = True: f = F_{x_1}(k) with k = weight of the other n coordinates; F stacked."""
    G = F.reshape(2, -1) if extra else F.reshape(1, -1)
    W = np.repeat(w[None, :], G.shape[0], axis=0) / G.shape[0]
    d = np.diff(G, axis=1)
    r2 = np.full(G.shape, 1e-300)
    r2[:, 1:] += k[1:] * d ** 2 / 4
    r2[:, :-1] += (n - k[:-1]) * d ** 2 / 4
    if extra:
        c = (G[0] - G[1]) / 2
        r2 += c[None, :] ** 2
    A = (W * r2 ** (p / 2)).sum()
    m = (W * G).sum()
    B = (W * pw(G, p)).sum() - abs(m) ** p
    u = W * p * r2 ** (p / 2 - 1)
    gd = (u[:, 1:] * k[1:] + u[:, :-1] * (n - k[:-1])) * d / 4
    gA = np.zeros(G.shape)
    gA[:, 1:] += gd
    gA[:, :-1] -= gd
    if extra:
        s = (u[0] + u[1]) * c / 2
        gA[0] += s
        gA[1] -= s
    gB = p * W * (np.sign(G) * pw(G, p - 1) - np.sign(m) * abs(m) ** (p - 1))
    return A / B, (gA / B - A * gB / B ** 2).ravel()


def partC():
    for n in (20, 100, 400, 1500):
        k, w = weights(n)
        z = (2 * k - n) / np.sqrt(n)
        for p in (4 / 3, 1.2, 1.1, 1.05):
            res = {}
            for extra in (False, True):
                best = np.inf
                for t in range(12):
                    a, b = 10 ** rng.uniform(-0.5, 1.3), rng.standard_normal() * (t % 3)
                    F = [np.tanh(a * (z - b / 2)), np.clip(a * (z - b / 2), -1, 1), z + rng.standard_normal() * (z ** 2 - 1) / 2][t % 3] + rng.standard_normal() * (t % 2) / 3
                    if extra:
                        c = 10 ** rng.uniform(-2, 0.5)
                        F = np.concatenate([c + F, -c + F * (1 if t % 4 else rng.standard_normal())])
                    F = F + 1e-4 * rng.standard_normal(F.size)
                    # preconditioning: optimise sqrt(weight)-scaled variables
                    sc = 1 / np.sqrt(np.tile(w, 2 if extra else 1) + 1e-6)
                    fun = lambda y: (lambda v, g: (v, g * sc))(*ratio_weight(y * sc, k, w, n, p, extra))
                    r = minimize(fun, F / sc, jac=True, method="L-BFGS-B", options={"maxiter": 3000, "maxfun": 4000})
                    best = min(best, r.fun)
                res[extra] = best
            tag = "theorem: >= 1" if p >= 4 / 3 - 1e-12 else "control, no claim"
            print(f"(C) n={n:5d} p={p:.4f}: min R_p, weight functions {res[False]:.6f};  functions of (x_1, weight) {res[True]:.6f}   [{tag}]", flush=True)


def partD():
    """one-dimensional Gaussian ratio, piecewise linear functions on a grid (midpoint rule); lower bound 1 must hold for p >= 4/3"""
    zed = np.linspace(-7, 7, 1401)
    mid = (zed[1:] + zed[:-1]) / 2
    h = zed[1] - zed[0]
    w = np.exp(-mid ** 2 / 2)
    w /= w.sum()

    def fun(y, p):                                # y = (value at -7, increments)
        inc = y[1:]
        val = y[0] + np.cumsum(inc) - inc / 2
        d = inc / h
        A = w @ pw(d, p)
        m = w @ val
        B = w @ pw(val, p) - abs(m) ** p
        gA = np.concatenate([[0], p * w * np.sign(d) * pw(d, p - 1) / h])
        gv = p * w * (np.sign(val) * pw(val, p - 1) - np.sign(m) * abs(m) ** (p - 1))
        cs = np.cumsum(gv[::-1])[::-1]
        gB = np.concatenate([[gv.sum()], cs - gv / 2])
        return A / B, gA / B - A * gB / B ** 2
    for p in (4 / 3, 1.2, 1.12, 1.11, 1.05):
        best = np.inf
        for t in range(8):
            a, b = 10 ** rng.uniform(-0.3, 1.0), 0.4 * rng.standard_normal() * (t % 2)
            f = np.tanh(a * (zed - b)) if t % 4 < 3 else zed + 0
            y0 = np.concatenate([[f[0]], np.diff(f)])
            r = minimize(fun, y0, args=(p,), jac=True, method="L-BFGS-B", options={"maxiter": 6000, "maxfun": 8000})
            best = min(best, r.fun)
        print(f"(D) Gaussian ratio in one variable, p={p:.4f}: smallest value found {best:.5f}", flush=True)


if __name__ == "__main__":
    partB()
    partD()
    partC()
    partA()
