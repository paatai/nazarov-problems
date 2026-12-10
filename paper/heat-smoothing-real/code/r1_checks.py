"""Numerical evidence for R1 (blind reconstruction B, heat-smoothing-real).

R1: p = 2m, m odd, g real (or complex) of degree <= k on {-1,1}^n:
    sum_i ||D_i g||_p^p <= min(mk, n) ||g||_p^p,
    ||Delta g||_p <= n^(1-1/p) min(mk, n)^(1/p) ||g||_p.

Checks:
  A. Lemma P: |a^m - b^m|/2 >= |(a-b)/2|^m for real a, b and odd m (fails for even m and complex a, b).
  B. Random and adversarial (L-BFGS, several restarts) maximization of
         R(g) = sum_i ||D_i g||_p^p / ||g||_p^p   over g in P^n_k (real and complex),
     compared with min(mk, n); also the Bernstein ratio ||Delta g||_p / ||g||_p.
  C. Control: the same maximization for even m (p = 4, 8), where Lemma P fails.
  D. Symmetric g (polynomials of degree <= k in |x|) for larger n.

Usage: nice -n 10 python3 r1_checks.py [quick]
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import time
import numpy as np
from math import comb, log
from scipy.optimize import minimize

RNG = np.random.default_rng(20261210)


def popcount(a):
    a = a.copy()
    c = np.zeros_like(a)
    while a.any():
        c += a & 1
        a >>= 1
    return c


def walsh_basis(n, k, return_sets=False):
    N = 1 << n
    xs = np.arange(N)
    Ss = np.array([S for S in range(N) if bin(S).count("1") <= k])
    W = (-1.0) ** popcount(xs[:, None] & Ss[None, :])
    if return_sets:
        return W, Ss
    return W


def structured_starts(Ss, k, cplx, count=6):
    """Characters w_S (|S| = k, k-1), perturbed, and sums of two characters, as starting points."""
    M = len(Ss)
    sizes = np.array([bin(int(S)).count("1") for S in Ss])
    out = []
    for size in (k, k - 1):
        pos = np.flatnonzero(sizes == size)
        if len(pos) == 0:
            continue
        for _ in range(count // 2):
            c = np.zeros(M)
            c[RNG.choice(pos)] = 1.0
            c += 0.05 * RNG.standard_normal(M)
            out.append(c)
        if len(pos) >= 2:
            c = np.zeros(M)
            c[RNG.choice(pos, 2, replace=False)] = 1.0
            c += 0.05 * RNG.standard_normal(M)
            out.append(c)
    if cplx:
        out = [np.concatenate([c, 0.05 * RNG.standard_normal(M)]) for c in out]
    return out


def flips(n):
    idx = np.arange(1 << n)
    return [idx ^ (1 << i) for i in range(n)]


def D(v, fl):
    return (v - v[fl]) / 2.0


def ratio_and_grad(c, W, FL, p, cplx):
    """-(log sum_i E|D_i g|^p - log E|g|^p) and its gradient in the coefficients."""
    N = W.shape[0]
    M = W.shape[1]
    if cplx:
        g = W @ (c[:M] + 1j * c[M:])
    else:
        g = W @ c
    F = 0.0
    accF = np.zeros(N, dtype=g.dtype)
    for fl in FL:
        u = D(g, fl)
        au = np.abs(u)
        F += np.mean(au ** p)
        accF += D((au ** (p - 2)) * u, fl)
    ag = np.abs(g)
    G = np.mean(ag ** p)
    accG = (ag ** (p - 2)) * g
    if cplx:
        gF = (p / N) * np.concatenate([W.T @ accF.real, W.T @ accF.imag])
        gG = (p / N) * np.concatenate([W.T @ accG.real, W.T @ accG.imag])
    else:
        gF = (p / N) * (W.T @ accF)
        gG = (p / N) * (W.T @ accG)
    val = -(np.log(F) - np.log(G))
    grad = -(gF / F) + gG / G
    return val, grad


def bern_and_grad(c, W, FL, p):
    """-(log E|Delta g|^p - log E|g|^p) for real g = W c."""
    N = W.shape[0]
    g = W @ c
    Lg = sum(D(g, fl) for fl in FL)
    aL = np.abs(Lg)
    F = np.mean(aL ** p)
    v = (aL ** (p - 2)) * Lg
    accF = sum(D(v, fl) for fl in FL)
    ag = np.abs(g)
    G = np.mean(ag ** p)
    gF = (p / N) * (W.T @ accF)
    gG = (p / N) * (W.T @ ((ag ** (p - 2)) * g))
    return -(np.log(F) - np.log(G)), -(gF / F) + gG / G


def maximize(fun, dim, restarts, args, starts=()):
    best = -np.inf
    inits = list(starts) + [RNG.standard_normal(dim) for _ in range(restarts)]
    for c0 in inits:
        res = minimize(fun, c0, args=args, jac=True, method="L-BFGS-B",
                       options={"maxiter": 3000, "gtol": 1e-10, "ftol": 1e-14})
        best = max(best, -res.fun)
    return best


def check_lemma_P():
    print("== A. Lemma P: min over samples of (|a^m-b^m|/2) / |(a-b)/2|^m ==")
    for m in (1, 3, 5, 7, 9):
        a = RNG.standard_normal(10 ** 6) * np.exp(RNG.uniform(-3, 3, 10 ** 6))
        b = RNG.standard_normal(10 ** 6) * np.exp(RNG.uniform(-3, 3, 10 ** 6))
        b[:1000] = -a[:1000] * (1 + 1e-9 * RNG.standard_normal(1000))  # near the equality case b = -a
        lhs = np.abs(a ** m - b ** m) / 2
        rhs = np.abs((a - b) / 2) ** m
        r = lhs / rhs
        print(f"  m={m}: min ratio = {r.min():.12f}  (Lemma P claims >= 1)")
    print("  m=2, a=1, b=-1: |a^2-b^2|/2 = 0 < |(a-b)/2|^2 = 1  (fails for even m)")
    w = np.exp(2j * np.pi / 3)
    print(f"  m=3, a=1, b=e^(2 pi i/3): |a^3-b^3|/2 = {abs(1 - w ** 3) / 2:.2e} < |(a-b)/2|^3 = {abs((1 - w) / 2) ** 3:.4f}"
          "  (fails for complex)")


def ratio_value(g, FL, p):
    return sum(np.mean(np.abs(D(g, fl)) ** p) for fl in FL) / np.mean(np.abs(g) ** p)


def check_cube(ns, ps, restarts, cplx_too=True):
    print("== B/C. Max of R(g) = sum_i ||D_i g||_p^p / ||g||_p^p over degree <= k (random + L-BFGS) ==")
    print("   columns: p m n k | random max | adversarial real | adversarial complex | min(mk,n) | best/bound | best/k")
    print("   (for even m or non-integer m the 'bound' min(mk,n) is only a reference value: R1 does not claim it)")
    worst = {}
    for p in ps:
        m = p / 2
        for n in ns:
            FL = flips(n)
            for k in range(1, n + 1):
                if k > 4 and k < n - 1 and n >= 9:
                    continue  # keep the run short: small k (the mk < n regime) and the top degrees
                W, Ss = walsh_basis(n, k, return_sets=True)
                M = W.shape[1]
                rnd = 0.0
                for _ in range(200):
                    c = RNG.standard_normal(M) * np.exp(RNG.uniform(-2, 2, M))
                    rnd = max(rnd, ratio_value(W @ c, FL, p))
                adv = maximize(ratio_and_grad, M, restarts, (W, FL, p, False), structured_starts(Ss, k, False))
                advc = (maximize(ratio_and_grad, 2 * M, max(2, restarts // 2), (W, FL, p, True), structured_starts(Ss, k, True, 2))
                        if cplx_too else -np.inf)
                adv, advc = np.exp(adv), np.exp(advc)
                bound = min(m * k, n)
                best = max(rnd, adv, advc)
                worst[(p, n, k)] = best
                flag = "" if best <= bound * (1 + 1e-9) else "  <-- EXCEEDS min(mk,n)"
                flagk = "" if best <= k * (1 + 1e-9) else "  (> k)"
                print(f"   {p:4.1f} {m:3.1f} {n:2d} {k:2d} | {rnd:9.5f} | {adv:9.5f} | {advc:9.5f} | {bound:4.1f} |"
                      f" {best / bound:6.4f} | {best / k:6.4f}{flag}{flagk}")
                sys.stdout.flush()
    return worst


def check_bernstein(ns, ps, restarts):
    print("== B'. Max of ||Delta g||_p / ||g||_p over real degree <= k vs n^(1-1/p) min(mk,n)^(1/p) ==")
    for p in ps:
        m = p // 2
        for n in ns:
            FL = flips(n)
            for k in range(1, n):
                if k > 3 and k < n - 1:
                    continue
                W = walsh_basis(n, k)
                val = np.exp(maximize(bern_and_grad, W.shape[1], restarts, (W, FL, p)) / p)
                bnd = n ** (1 - 1 / p) * min(m * k, n) ** (1 / p)
                flag = "" if val <= bnd * (1 + 1e-9) else "  <-- EXCEEDS"
                print(f"   p={p:2d} n={n:2d} k={k:2d}: max ratio {val:8.5f}  bound {bnd:8.5f}  (k^2={k * k}, n={n}){flag}")
                sys.stdout.flush()


def sym_tables(n):
    j = np.arange(n + 1)
    wts = np.array([comb(n, int(t)) for t in j], dtype=float) / 2.0 ** n
    return j, wts


def sym_ratio_and_grad(c, B, j, wts, n, p):
    """Symmetric g(x) = G(|x|), G = B c (Chebyshev basis in t = 1 - 2j/n).
    sum_i E|D_i g|^p = sum_j w_j [ (n-j) |(G_j - G_{j+1})/2|^p + j |(G_j - G_{j-1})/2|^p ]."""
    G = B @ c
    up = (G[:-1] - G[1:]) / 2.0          # index j = 0..n-1, weight (n-j) w_j ; equals - (G_{j+1}-G_j)/2
    F = np.sum(wts[:-1] * (n - j[:-1]) * np.abs(up) ** p) + np.sum(wts[1:] * j[1:] * np.abs(up) ** p)
    # second sum: at |x| = j >= 1, j coordinates go to j-1: |(G_j - G_{j-1})/2|^p = |up[j-1]|^p
    coef = wts[:-1] * (n - j[:-1]) + wts[1:] * j[1:]
    dF_dup = p * coef * np.abs(up) ** (p - 2) * up
    dF_dG = np.zeros(n + 1)
    dF_dG[:-1] += dF_dup / 2.0
    dF_dG[1:] -= dF_dup / 2.0
    Gv = np.sum(wts * np.abs(G) ** p)
    dG_dG = p * wts * np.abs(G) ** (p - 2) * G
    val = -(np.log(F) - np.log(Gv))
    grad = -(B.T @ dF_dG) / F + (B.T @ dG_dG) / Gv
    return val, grad


def check_symmetric(ns, ps, restarts):
    print("== D. Symmetric g: max of sum_i ||D_i g||_p^p / ||g||_p^p over symmetric degree <= k ==")
    for p in ps:
        m = p // 2
        for n in ns:
            j, wts = sym_tables(n)
            t = 1 - 2 * j / n
            for k in sorted(set([1, 2, 3, max(1, n // (3 * m)), max(1, n // (2 * m)), max(1, n // m - 1)])):
                if k > n:
                    continue
                B = np.polynomial.chebyshev.chebvander(t, k)
                best = maximize(sym_ratio_and_grad, k + 1, restarts, (B, j, wts, n, p))
                val = np.exp(best)
                bound = min(m * k, n)
                flag = "" if val <= bound * (1 + 1e-9) else "  <-- EXCEEDS"
                print(f"   p={p:2d} n={n:3d} k={k:3d}: max {val:10.5f}   min(mk,n) = {bound:4d}   ratio/bound {val / bound:6.4f}{flag}")
                sys.stdout.flush()


if __name__ == "__main__":
    quick = len(sys.argv) > 1 and sys.argv[1] == "quick"
    t0 = time.time()
    check_lemma_P()
    if quick:
        check_cube([4, 6], [6, 4], 3)
    elif len(sys.argv) > 1 and sys.argv[1] == "control":
        check_cube([4, 6, 8, 9], [4, 8, 3], 4, cplx_too=False)
    elif len(sys.argv) > 1 and sys.argv[1] == "sym":
        check_symmetric([30, 60, 120], [6, 10, 4], 8)
    else:
        check_cube([3, 4, 5, 6, 7, 8, 9, 10], [6, 10], 6)
        check_bernstein([6, 8, 10], [6, 10], 6)
    print(f"elapsed {time.time() - t0:.1f}s")
