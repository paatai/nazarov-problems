"""Numerical evidence for R3, R4, R5 (blind reconstruction B, heat-smoothing-real).

R4, inequality (2) of the reconstruction: for every h on {-1,1}^n and 1 < q < oo, with r = max(q, q'),
    (1/n) sum_i ||D_i h||_q^q <= (1 - c_h^r)^(q/r) ||h||_q^q,   c_h := 1 - ||Delta h||_q / (n ||h||_q)  (>= 0).
R4, full chain (function-wise form): for real g and odd m, with c := 1 - ||Delta g^m||_q / (n ||g^m||_q),
    (1/n) sum_i ||D_i g||_{mq}^{mq} <= (1 - c^r)^(q/r) ||g||_{mq}^{mq},  ||Delta g||_{mq} <= (1 - c^r)^(1/(mr)) n ||g||_{mq}.
R3: p = 2m, m odd, f in T^n_d real: E[(Delta f) f^(p-1)] >= lambda ||f||_p^p, lambda = n - n^(1-1/p) min(m(n-d), n)^(1/p).
R5: symmetric f of degree <= k (polynomial of degree <= k in |x|), n up to 400:
    E[|f|^p 1{|sum x_i| >= s}] <= 2 e^(-lam) ||f||_p^p, s = sqrt(2 n (a_p k + lam) / b_p).

Usage: nice -n 10 python3 r3_r4_r5_checks.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import time
import numpy as np
from math import comb, log, sqrt
from scipy.optimize import minimize
from r1_checks import walsh_basis, flips, D, popcount

RNG = np.random.default_rng(7)


def norms(h, q):
    return np.mean(np.abs(h) ** q) ** (1 / q)


def r4_ineq2_slack(h, FL, q):
    n = len(FL)
    r = max(q, q / (q - 1))
    nh = norms(h, q)
    Lh = sum(D(h, fl) for fl in FL)
    c = 1 - norms(Lh, q) / (n * nh)
    lhs = np.mean([np.mean(np.abs(D(h, fl)) ** q) for fl in FL])
    rhs = (1 - c ** r) ** (q / r) * nh ** q
    return lhs / rhs, c


def check_r4():
    print("== R4 (2): max over h of LHS/RHS (must be <= 1); random h of various degrees, and L-BFGS-free random search ==")
    for n in (4, 6, 8):
        FL = flips(n)
        for q in (1.25, 1.5, 2.0, 3.0, 4.0, 6.0):
            worst, cw = 0.0, None
            for k in range(0, n + 1):
                W = walsh_basis(n, k)
                for _ in range(150):
                    coef = RNG.standard_normal(W.shape[1]) * np.exp(RNG.uniform(-3, 3, W.shape[1]))
                    h = W @ coef
                    s, c = r4_ineq2_slack(h, FL, q)
                    if s > worst:
                        worst, cw = s, c
            # local random-walk hill climbing on the worst case direction
            print(f"   n={n} q={q:4.2f}: max LHS/RHS = {worst:.6f} (at c_h = {cw:.4f})"
                  + ("" if worst <= 1 + 1e-12 else "  <-- VIOLATION"))
            sys.stdout.flush()
    print("== R4 chain with h = g^m (function-wise constants) ==")
    for n in (6, 8):
        FL = flips(n)
        for q in (1.25, 1.5, 2.0, 3.0):
            r = max(q, q / (q - 1))
            for m in (1, 3, 5):
                worst1, worst2 = 0.0, 0.0
                for k in (1, 2, 3):
                    W = walsh_basis(n, k)
                    for _ in range(150):
                        g = W @ (RNG.standard_normal(W.shape[1]) * np.exp(RNG.uniform(-2, 2, W.shape[1])))
                        h = g ** m
                        Lh = sum(D(h, fl) for fl in FL)
                        c = 1 - norms(Lh, q) / (n * norms(h, q))
                        p = m * q
                        lhs1 = np.mean([np.mean(np.abs(D(g, fl)) ** p) for fl in FL])
                        rhs1 = (1 - c ** r) ** (q / r) * np.mean(np.abs(g) ** p)
                        Lg = sum(D(g, fl) for fl in FL)
                        lhs2 = norms(Lg, p)
                        rhs2 = (1 - c ** r) ** (1 / (m * r)) * n * norms(g, p)
                        worst1 = max(worst1, lhs1 / rhs1)
                        worst2 = max(worst2, lhs2 / rhs2)
                flag = "" if max(worst1, worst2) <= 1 + 1e-12 else "  <-- VIOLATION"
                print(f"   n={n} q={q:4.2f} m={m}: max ratio (influence form) {worst1:.6f}, (Bernstein form) {worst2:.6f}{flag}")
                sys.stdout.flush()


def check_r3():
    print("== R3: min over f in T^n_d of E[(Delta f) f^(p-1)] / E f^p (L-BFGS) vs lambda ==")
    for p in (6, 10):
        m = p // 2
        for n in (6, 8, 10):
            FL = flips(n)
            N = 1 << n
            xs = np.arange(N)
            for d in range(max(1, n - 3), n + 1):
                Ss = np.array([S for S in range(N) if bin(S).count("1") >= d])
                W = (-1.0) ** popcount(xs[:, None] & Ss[None, :])

                def fun(c):
                    f = W @ c
                    Lf = sum(D(f, fl) for fl in FL)
                    A = np.mean(Lf * f ** (p - 1))
                    Bv = np.mean(f ** p)
                    # gradients: d/dc E[(Lf) f^(p-1)] = W^T [L f^(p-1) + (p-1) f^(p-2) Lf] / N  (L self-adjoint)
                    Lfp = sum(D(f ** (p - 1), fl) for fl in FL)
                    gA = W.T @ (Lfp + (p - 1) * f ** (p - 2) * Lf) / N
                    gB = W.T @ (p * f ** (p - 1)) / N
                    return A / Bv, gA / Bv - A * gB / Bv ** 2

                best = np.inf
                for _ in range(6):
                    res = minimize(fun, RNG.standard_normal(W.shape[1]), jac=True, method="L-BFGS-B",
                                   options={"maxiter": 2000})
                    best = min(best, res.fun)
                k = n - d
                lam = n - n ** (1 - 1 / p) * min(m * k, n) ** (1 / p)
                flag = "" if best >= lam - 1e-9 else "  <-- VIOLATION"
                print(f"   p={p:2d} n={n:2d} d={d:2d}: min Poincare quotient {best:8.5f}  lambda {lam:8.5f}  (d = {d}){flag}")
                sys.stdout.flush()


def ab(p):
    if p >= 2:
        return (p / 2) * log(2 * p - 1), 0.5
    return ((4 - p) / 2) * log(3), 1 - p / 4


def check_r5():
    print("== R5: symmetric f of degree <= k; max over f (L-BFGS, Chebyshev basis) of E[|f|^p 1{|sum x|>=s}]/||f||_p^p"
          " vs 2 e^(-lam) ==")
    for p in (1.25, 1.5, 2.0, 4.0, 6.0):
        a, b = ab(p)
        for n in (100, 400):
            j = np.arange(n + 1)
            lw = np.array([log(comb(n, int(t))) for t in j]) - n * log(2)
            t = 1 - 2 * j / n
            for k in (0, 1, 2, 4):
                Bm = np.polynomial.chebyshev.chebvander(t, k)
                for lam in (0.0, 1.0, 3.0):
                    s = sqrt(2 * n * (a * k + lam) / b)
                    if s > n:
                        continue
                    mask = np.abs(n - 2 * j) >= s - 1e-12

                    def fun(c):
                        F = Bm @ c
                        aF = np.abs(F) + 1e-300
                        lv = lw + p * np.log(aF)
                        mx = lv.max()
                        e = np.exp(lv - mx)
                        tot = e.sum()
                        top = e[mask].sum() + 1e-300
                        dl = p * np.sign(F) / aF  # d lv / dF
                        g_top = Bm.T @ (np.where(mask, e, 0) * dl) / top
                        g_tot = Bm.T @ (e * dl) / tot
                        return -(np.log(top) - np.log(tot)), -(g_top - g_tot)

                    best = -np.inf
                    starts = [RNG.standard_normal(k + 1) for _ in range(8)]
                    if k >= 1:
                        e1 = np.zeros(k + 1)
                        e1[k] = 1.0
                        starts.append(e1)
                    for c0 in starts:
                        res = minimize(fun, c0, jac=True, method="L-BFGS-B", options={"maxiter": 2000})
                        best = max(best, -res.fun)
                    val = np.exp(best)
                    bound = 2 * np.exp(-lam)
                    flag = "" if val <= bound * (1 + 1e-9) else "  <-- VIOLATION"
                    print(f"   p={p:4.2f} n={n:3d} k={k} lam={lam:3.1f}: s={s:7.2f}  max ratio {val:.3e}  bound {bound:.3e}{flag}")
                    sys.stdout.flush()


if __name__ == "__main__":
    t0 = time.time()
    what = sys.argv[1:] or ["r4", "r3", "r5"]
    if "r4" in what:
        check_r4()
    if "r3" in what:
        check_r3()
    if "r5" in what:
        check_r5()
    print(f"elapsed {time.time() - t0:.1f}s")
