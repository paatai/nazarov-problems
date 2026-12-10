"""Paper audit 2 (version 2): tests of Theorem H, Corollary I(b) and the logic of Proposition J on cubes of dimension n <= 6.

Theorem H: m odd, p = 2m, deg g <= k  ==>  sum_i ||D_i g||_p^p <= min(mk, n) ||g||_p^p.
Parts:
  1. pointwise inequality |a^m - b^m| >= 2^(1-m)|a-b|^m: exact integer check on a grid; complex version for z|z|^(m-1).
  2. exact integer enumeration: all coefficient vectors in {-1,0,1}^N (N = dim P^n_k <= 11), exact integer comparison;
     for every g also deg(g^m) <= mk and the Dirichlet identity, exactly.
  3. adversarial search (L-BFGS on the ratio, analytic gradient) over real and complex P^n_k, all n <= 6, 0 <= k <= n, m in {1,3,5}.
  4. Corollary I(b): minimise ||Delta f||_p/||f||_p and E[(Delta f) f^(p-1)]/||f||_p^p over real T^n_d and compare with lambda.
  5. Proposition J, per-function form of the proof (h = g^m, c_h = 1 - ||Delta h||_q/(n||h||_q)).
Usage: OMP_NUM_THREADS=1 python3 test_thmH_small_cubes.py [seed]
"""
import itertools
import sys
import time

import numpy as np
from scipy.optimize import minimize

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 20261210
rng = np.random.default_rng(SEED)
T0 = time.time()


def cube(n):
    N = 1 << n
    X = np.array([[1 - 2 * ((x >> j) & 1) for j in range(n)] for x in range(N)], dtype=np.int64)
    W = np.ones((N, N), dtype=np.int64)
    for S in range(N):
        for j in range(n):
            if (S >> j) & 1:
                W[:, S] *= X[:, j]
    deg = np.array([bin(S).count("1") for S in range(N)])
    flips = np.array([[x ^ (1 << j) for x in range(N)] for j in range(n)])
    return W, deg, flips


def ratio_and_grad(g, flips, p):
    """R = sum_i E|D_i g|^p / E|g|^p and its gradient with respect to g (real part + i * imaginary part)."""
    Dg = (g[None, :] - g[flips]) / 2.0
    aD = np.abs(Dg)
    A = np.mean(np.sum(aD ** p, axis=0))
    ag = np.abs(g)
    B = np.mean(ag ** p)
    R = A / B
    V = aD ** (p - 2) * Dg
    gA = np.zeros_like(g)
    for i in range(flips.shape[0]):
        gA = gA + (V[i] - V[i][flips[i]]) / 2.0
    gA = gA * p / g.size
    gB = p * ag ** (p - 2) * g / g.size
    return R, (gA - R * gB) / B


def maximise_ratio(M, flips, p, starts, cplx):
    N = M.shape[1]

    def fun(c):
        coef = c[:N] + 1j * c[N:] if cplx else c
        g = M @ coef
        if np.mean(np.abs(g) ** p) < 1e-300:
            return 0.0, np.zeros_like(c)
        R, gr = ratio_and_grad(g, flips, p)
        gc = M.T @ gr
        if cplx:
            gc = np.concatenate([gc.real, gc.imag])
        return -R, -gc

    best = 0.0
    for _ in range(starts):
        c0 = rng.standard_normal(2 * N if cplx else N)
        res = minimize(fun, c0, jac=True, method="L-BFGS-B", options={"maxiter": 400})
        best = max(best, -res.fun, -fun(c0)[0])
    return best


out = []


def log(s):
    print(s, flush=True)
    out.append(s)


log(f"seed {SEED}")

# 1. pointwise inequality
bad = 0
for m in (1, 3, 5, 7):
    for a in range(-12, 13):
        for b in range(-12, 13):
            if 2 ** (m - 1) * abs(a ** m - b ** m) < abs(a - b) ** m:
                bad += 1
log(f"[1] exact integer check of 2^(m-1)|a^m-b^m| >= |a-b|^m, m in 1,3,5,7, a,b in [-12,12]: violations = {bad}")
z = rng.standard_normal((200000, 2)) @ np.array([1, 1j]) * np.exp(rng.uniform(-2, 2, 200000))
w = rng.standard_normal((200000, 2)) @ np.array([1, 1j]) * np.exp(rng.uniform(-2, 2, 200000))
for m in (3, 5):
    lhs = np.abs(z * np.abs(z) ** (m - 1) - w * np.abs(w) ** (m - 1))
    rhs = 2.0 ** (1 - m) * np.abs(z - w) ** m
    lhs2 = np.abs(z ** m - w ** m)
    log(f"[1] complex m={m}: min |z|z|^(m-1)-w|w|^(m-1)| / (2^(1-m)|z-w|^m) = {np.min(lhs / rhs):.6f} (should be >= 1); "
        f"with plain z^m: min ratio = {np.min(lhs2 / rhs):.2e} (z^m fails for complex values)")
om = np.exp(2j * np.pi / 3)
log(f"[1] explicit: m=3, a=1, b=e^(2 pi i/3): |a^3-b^3| = {abs(1 - om ** 3):.1e}, 2^(-2)|a-b|^3 = {abs(1 - om) ** 3 / 4:.4f}")

# 2. exact enumeration
log("[2] exact integer enumeration over {-1,0,1}^N (all nonzero coefficient vectors), p = 2m:")
for n in range(1, 7):
    W, deg, flips = cube(n)
    for k in range(0, n + 1):
        M = W[:, deg <= k]
        N = M.shape[1]
        if N > 11:
            continue
        C = np.array(list(itertools.product((-1, 0, 1), repeat=N)), dtype=np.int64)
        C = C[np.any(C != 0, axis=1)]
        G = C @ M.T
        for m in (1, 3, 5):
            p = 2 * m
            bound = min(m * k, n)
            diff = G[:, None, :] - G[:, flips]
            lhs = np.sum(np.abs(diff) ** p, axis=(1, 2))
            rhs = (2 ** p) * bound * np.sum(np.abs(G) ** p, axis=1)
            viol = int(np.sum(lhs > rhs))
            H = G ** m
            Hhat = H @ W
            degviol = int(np.sum(np.abs(Hhat[:, deg > m * k]) > 0))
            dir_lhs = np.sum((H[:, None, :] - H[:, flips]) ** 2, axis=(1, 2)) * (1 << n)
            dir_rhs = 4 * np.sum(deg[None, :] * Hhat ** 2, axis=1)
            dirviol = int(np.sum(dir_lhs != dir_rhs))
            pw = int(np.sum(2 ** (m - 1) * np.abs(H[:, None, :] - H[:, flips]) < np.abs(diff) ** m))
            ratio = np.max(lhs / ((2 ** p) * np.sum(np.abs(G) ** p, axis=1)))
            log(f"    n={n} k={k} m={m}: {len(C)} vectors; max ratio {ratio:.4f} <= bound {bound}; violations {viol}; "
                f"deg(g^m)>mk {degviol}; Dirichlet identity mismatches {dirviol}; pointwise violations {pw}")

# 3. adversarial search
log("[3] adversarial search, max of sum_i ||D_i g||_p^p / ||g||_p^p (L-BFGS, analytic gradient):")
worst = 0.0
worst_conj = 0.0
for n in range(1, 7):
    W, deg, flips = cube(n)
    for k in range(1, n + 1):
        M = W[:, deg <= k].astype(float)
        row = []
        for m in (1, 3, 5):
            p = 2 * m
            bound = min(m * k, n)
            rr = maximise_ratio(M, flips, p, 6, False)
            rc = maximise_ratio(M, flips, p, 4, True)
            worst = max(worst, rr / bound, rc / bound)
            if m > 1:
                worst_conj = max(worst_conj, rr / k)
            row.append(f"m={m}: real {rr:.4f}, complex {rc:.4f} (bound {bound})")
        log(f"    n={n} k={k}: " + "; ".join(row))
log(f"[3] largest ratio / min(mk,n) found: {worst:.6f} (Theorem H needs <= 1)")
log(f"[3] largest ratio / k found for real g, m in 3,5: {worst_conj:.6f} (numerical conjecture of the paper needs <= 1)")

# 4. Corollary I(b)
log("[4] Corollary I(b): min over real T^n_d of ||Delta f||_p/||f||_p and of E[(Delta f) f^(p-1)]/||f||_p^p vs lambda:")


def minimise_q(M, lap, p, starts, kind):
    def fun(c):
        f = M @ c
        Bf = np.mean(np.abs(f) ** p)
        Lf = lap @ f
        if kind == "W":
            A = np.mean(np.abs(Lf) ** p)
            gA = p * lap.T @ (np.abs(Lf) ** (p - 2) * Lf) / f.size
        else:
            A = np.mean(Lf * f ** (p - 1))
            gA = (lap.T @ (f ** (p - 1)) + (p - 1) * Lf * f ** (p - 2)) / f.size
        gB = p * np.abs(f) ** (p - 2) * f / f.size
        Q = A / Bf
        return Q, M.T @ ((gA - Q * gB) / Bf)

    best = np.inf
    for _ in range(starts):
        res = minimize(fun, rng.standard_normal(M.shape[1]), jac=True, method="L-BFGS-B", options={"maxiter": 400})
        best = min(best, res.fun)
    return best


worst4 = np.inf
for n in range(2, 7):
    W, deg, flips = cube(n)
    lap = np.diag(deg.astype(float))
    lap = W @ lap @ W.T / (1 << n)
    for d in range(1, n + 1):
        M = W[:, deg >= d].astype(float)
        for m in (1, 3, 5):
            p = 2 * m
            lam = n - n ** (1 - 1 / p) * min(m * (n - d), n) ** (1 / p)
            qW = minimise_q(M, lap, p, 4, "W") ** (1 / p)
            qP = minimise_q(M, lap, p, 4, "P")
            worst4 = min(worst4, qW - lam, qP - lam)
            if lam > 0:
                log(f"    n={n} d={d} m={m}: lambda={lam:.4f}; min ||Df||/||f|| = {qW:.4f}; min E[(Df)f^(p-1)]/E f^p = {qP:.4f}")
log(f"[4] min over all cells of (computed minimum - lambda): {worst4:.3e} (should be >= 0 up to rounding)")

# 5. Proposition J, per-function form of the proof
log("[5] Proposition J per-function check: avg_i ||D_i g||_{mq}^{mq} <= (1-c_h^r)^{q/r} ||g||_{mq}^{mq}, h = g^m:")
viol5 = 0
tight5 = 0.0
cl5 = 0
for n in range(2, 7):
    W, deg, flips = cube(n)
    lap = W @ np.diag(deg.astype(float)) @ W.T / (1 << n)
    for k in range(1, n + 1):
        M = W[:, deg <= k].astype(float)
        for q in (1.25, 1.5, 2.0, 3.0):
            r = max(q, q / (q - 1))
            for m in (1, 3):
                for _ in range(300):
                    c = rng.standard_normal(M.shape[1]) * rng.exponential(1.0, M.shape[1]) ** 2
                    g = M @ c
                    h = g ** m
                    nh = np.mean(np.abs(h) ** q) ** (1 / q)
                    ch = max(0.0, 1 - np.mean(np.abs(lap @ h) ** q) ** (1 / q) / (n * nh))
                    lhs = np.mean(np.abs((g[None, :] - g[flips]) / 2) ** (m * q))
                    rhs = (1 - ch ** r) ** (q / r) * np.mean(np.abs(g) ** (m * q))
                    viol5 += lhs > rhs * (1 + 1e-12)
                    tight5 = max(tight5, lhs / rhs)
                    Eh = (h[None, :] + h[flips]) / 2
                    Dh = (h[None, :] - h[flips]) / 2
                    nE = np.mean(np.abs(Eh) ** q, axis=1) ** (1 / q)
                    nD = np.mean(np.abs(Dh) ** q, axis=1) ** (1 / q)
                    cl5 += int(np.sum(nE ** r + nD ** r > nh ** r * (1 + 1e-12)))
                    assert np.allclose(Eh.sum(axis=0), n * h - lap @ h, atol=1e-8 * (1 + np.abs(h).max()))
log(f"[5] violations: {viol5}; largest lhs/rhs: {tight5:.6f}; Clarkson per-coordinate violations: {cl5}; sum_i E_i h = nh - Delta h: OK")
log(f"total time {time.time() - T0:.1f} s")
