"""Hostile-audit numerics (evidence only) for constructor_A.md, target kostlan-upper-tail: the re-centring identity (3.5) and the
cell charts (3.8).

(3.5) Chart (c,O), u_* in R^m with |u_*| <= n, rho_* = (1+|u_*|^2/n)^(1/2), c' = psi_{c,O}(u_*), O' any isometry onto c'^perp,
T'(u_*+h) = O'^{-1} P_{c'perp} O h / (rho_* + u_*.h/(n rho_*)).  Claims: (a) psi_{c,O}(u_*+h) = psi_{c',O'}(T'(u_*+h));
(b) singular values of DT'(u_*) lie in [rho_*^-2, rho_*^-1], |D^2 T'(u_*)| <= 2; (c) |u_*||h| <= n/2 implies |T'(u_*+h)| <= 2|h|.
(3.8) Face chart y_i(v) = (e_i+v)/|e_i+v|, v in [-1,1]^m; cube Q_j of side s' in [s/2, s] inside [-sqrt n, sqrt n]^m, centre u_j,
c_j = y_i(u_j/sqrt n); K_j = T_j(Q_j) with y_i(u/sqrt n) = psi_j(T_j(u)).  Claims: K_j is convex and K_j is in the closed ball B(0, sqrt(m) s).

Run:  OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 recentring.py > recentring.out
"""
import itertools
import math
import numpy as np

rng = np.random.default_rng(31)


def rand_isometry(c):
    m = len(c) - 1
    a = rng.standard_normal((m + 1, m))
    a -= np.outer(c, c @ a)
    q, _ = np.linalg.qr(a)
    return q[:, :m]


def psi(c, O, u, n):
    x = c + O @ u / math.sqrt(n)
    return x / np.linalg.norm(x)


def Tprime(c, O, us, cp, Op, h, n):
    rs = math.sqrt(1 + us @ us / n)
    v = O @ h
    v = v - cp * (cp @ v)
    return Op.T @ v / (rs + us @ h / (n * rs))


def check_35(trials=20000):
    worst_a, sv_bad, d2_worst, c_worst = 0.0, 0, 0.0, 0.0
    for _ in range(trials):
        m = int(rng.integers(2, 5))
        n = int(rng.integers(50, 5000))
        c = rng.standard_normal(m + 1)
        c /= np.linalg.norm(c)
        O = rand_isometry(c)
        us = rng.standard_normal(m)
        us *= rng.random() * min(n, 3 * math.sqrt(n)) / np.linalg.norm(us)
        cp = psi(c, O, us, n)
        Op = rand_isometry(cp)
        rs = math.sqrt(1 + us @ us / n)
        # (c): |u_*||h| <= n/2
        hmax = n / (2 * max(np.linalg.norm(us), 1e-9))
        h = rng.standard_normal(m)
        h *= rng.random() * min(hmax, 10 * math.sqrt(n)) / np.linalg.norm(h)
        t = Tprime(c, O, us, cp, Op, h, n)
        lhs = psi(c, O, us + h, n)
        rhs = psi(cp, Op, t, n)
        worst_a = max(worst_a, np.linalg.norm(lhs - rhs))
        c_worst = max(c_worst, np.linalg.norm(t) / (2 * np.linalg.norm(h)))
        # (b): Jacobian by central differences
        eps = 1e-6 * max(1.0, math.sqrt(n) / 10)
        J = np.zeros((m, m))
        for i in range(m):
            e = np.zeros(m)
            e[i] = eps
            J[:, i] = (Tprime(c, O, us, cp, Op, e, n) - Tprime(c, O, us, cp, Op, -e, n)) / (2 * eps)
        sv = np.linalg.svd(J, compute_uv=False)
        if sv.max() > 1 / rs + 1e-6 or sv.min() < 1 / rs ** 2 - 1e-6:
            sv_bad += 1
        # second derivative along random unit directions: |d^2/dt^2 T'(t v)| at t = 0
        for _k in range(3):
            v = rng.standard_normal(m)
            v /= np.linalg.norm(v)
            e2 = 1e-3
            d2 = (Tprime(c, O, us, cp, Op, e2 * v, n) - 2 * Tprime(c, O, us, cp, Op, 0 * v, n) + Tprime(c, O, us, cp, Op, -e2 * v, n)) / e2 ** 2
            d2_worst = max(d2_worst, np.linalg.norm(d2) / 2.0)
    print(f"(3.5)(a) max |psi_(c,O)(u*+h) - psi_(c',O')(T'(u*+h))| over {trials} trials: {worst_a:.2e}")
    print(f"(3.5)(b) trials with a singular value of DT'(u*) outside [rho*^-2, rho*^-1]: {sv_bad}")
    print(f"(3.5)(b) max |D^2T'(u*)[v,v]| / 2! over unit v: {d2_worst:.4f}  (claim <= 1)")
    print(f"(3.5)(c) max |T'(u*+h)| / (2|h|) when |u*||h| <= n/2: {c_worst:.4f}  (claim <= 1)")


def check_38(trials=300):
    worst_ball, nonconvex = 0.0, 0
    for _ in range(trials):
        m = int(rng.integers(2, 4))
        s = float(rng.choice([16.0, 20.0, 32.0]))
        n = int(m * s * s * (1 + 3 * rng.random()))
        K = math.ceil(2 * math.sqrt(n) / s)
        sp = 2 * math.sqrt(n) / K
        k = rng.integers(0, K, size=m)
        lo = -math.sqrt(n) + sp * k
        uj = lo + sp / 2
        e = np.eye(m + 1)
        i = int(rng.integers(0, m + 1))
        others = [l for l in range(m + 1) if l != i]
        Oi = e[:, others]
        ci = e[:, i]
        cj = psi(ci, Oi, uj, n)
        Oj = rand_isometry(cj)
        pts = []
        for corner in itertools.product([0.0, 1.0], repeat=m):
            u = lo + sp * np.array(corner)
            pts.append(Tprime(ci, Oi, uj, cj, Oj, u - uj, n))
        for _r in range(200):
            u = lo + sp * rng.random(m)
            t = Tprime(ci, Oi, uj, cj, Oj, u - uj, n)
            worst_ball = max(worst_ball, np.linalg.norm(t) / (math.sqrt(m) * s))
        # convexity of K_j: images of segments are segments (projective map): check collinearity of images of 3 collinear points
        for _r in range(50):
            a, b = lo + sp * rng.random(m), lo + sp * rng.random(m)
            tt = rng.random()
            pa, pb, pm = (Tprime(ci, Oi, uj, cj, Oj, x - uj, n) for x in (a, b, (1 - tt) * a + tt * b))
            # pm must lie on the segment [pa, pb]
            d = pb - pa
            lam = float((pm - pa) @ d / (d @ d))
            if not (-1e-9 <= lam <= 1 + 1e-9) or np.linalg.norm(pa + lam * d - pm) > 1e-8 * (1 + np.linalg.norm(d)):
                nonconvex += 1
    print(f"(3.8) max |T_j(u)| / (sqrt(m) s) over u in Q_j: {worst_ball:.4f}  (claim <= 1)")
    print(f"(3.8) segment-to-segment failures of T_j on Q_j: {nonconvex}")


if __name__ == "__main__":
    check_35()
    check_38()
