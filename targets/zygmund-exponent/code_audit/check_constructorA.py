"""Hostile audit, zygmund-exponent: independent checks of constructor_A §2, §4, §5 (evidence only).

(1) Lemma 2.4: the first blocks of Lambda_infinity form a Sidon set (R = 1).
(2) Proposition 2.3, through its own test function: the explicit f of Lemma 2.2 (W = S_p, a = H = p^2, x0 = 0) has
    int_{J_p}|f|^2 / ||f||^2 <= (2/(3 pi e^2)) e^{-2(p-1)}; also lambda_min(T_{J_p}) by a high-precision Cholesky test.
(3) Proposition 4.1, through its own subspace V = {h^{(j)}(0) = 0, j < floor(p/2)}: the largest Rayleigh quotient of T_J
    on V is <= mu p 4^{1-p}, mu = 1/(12 pi e p).
(4) Lemma 5.1 (left-aligned and centred holes): mu(E_t) < mu(E)/2 at t = d_L/(n+1), exact grid.
Single-threaded, mpmath + numpy; about a minute.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import math

import mpmath as mp
import numpy as np


def sidon_block(p):
    return sorted(2 * p * k + (k * k) % p for k in range(p))


def next_prime(m):
    m = max(m, 2)
    while True:
        if all(m % q for q in range(2, int(m ** 0.5) + 1)):
            return m
        m += 1


def check_lemma24():
    X, p_prev, Lam = 0, 2, []
    for l in range(2):
        p = next_prime(max(2 * X + 2, p_prev + 1, 3))
        B = [5 * p * p + s for s in sidon_block(p)]
        Lam += B
        X, p_prev = max(B), p
    diffs = {}
    for a in Lam:
        for b in Lam:
            if a != b:
                diffs[a - b] = diffs.get(a - b, 0) + 1
    print(f"(1) Lemma 2.4: first two blocks, |Lambda| = {len(Lam)}, R = max_r N(r) = {max(diffs.values())} (claim 1)")


def gram_arc(S, x0, ell):
    """Matrix of T_J for J = [x0 - ell/2, x0 + ell/2] on the basis e_s, s in S (mp, Hermitian)."""
    n = len(S)
    T = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            d = S[i] - S[j]
            if d == 0:
                T[i, j] = ell
            else:
                T[i, j] = mp.sin(mp.pi * d * ell) / (mp.pi * d) * mp.expjpi(-2 * d * x0) if x0 else \
                    mp.sin(mp.pi * d * ell) / (mp.pi * d)
    return T


def vanishing_coeffs(S, a, m):
    """Unit vectors spanning {c : sum_w c_w (w - a)^j = 0, j < m} (x0 = 0); returns an orthonormal basis (mp)."""
    k = len(S)
    A = mp.matrix(m, k)
    for j in range(m):
        for i, w in enumerate(S):
            A[j, i] = mp.mpf(w - a) ** j
    # null space via QR of A^T: last k - m columns of Q
    Qm, Rm = mp.qr(A.T, mode="full")
    basis = [Qm[:, c] for c in range(m, k)]
    return basis


def check_prop23_41(primes):
    print("(2) Prop 2.3 via the Lemma 2.2 test function; (3) Prop 4.1 via the subspace V")
    for p in primes:
        mp.mp.dps = 40 + 3 * p
        S = sidon_block(p)
        a = p * p
        # (2) test function: vanishing to order p-1 at 0
        ell = mp.mpf(2) / (3 * mp.pi * mp.e ** 2 * p)
        T = gram_arc(S, 0, ell)
        c = vanishing_coeffs(S, a, p - 1)[0]
        num = (c.T * T * c)[0]
        rq = num / (c.T * c)[0]
        bound = mp.mpf(2) / (3 * mp.pi * mp.e ** 2) * mp.e ** (-2 * (p - 1))
        # lambda_min test: T - bound*I positive definite? (Cholesky succeeds iff lambda_min > bound)
        try:
            mp.cholesky(T - bound * mp.eye(p))
            lam_gt_bound = True
        except ZeroDivisionError:
            lam_gt_bound = False
        except ValueError:
            lam_gt_bound = False
        # (3) subspace V
        mu = mp.mpf(1) / (12 * mp.pi * mp.e * p)
        T2 = gram_arc(S, 0, mu)
        m = p // 2
        Vb = vanishing_coeffs(S, a, m)
        dimV = len(Vb)
        Vmat = mp.matrix(p, dimV)
        for cidx, v in enumerate(Vb):
            for r in range(p):
                Vmat[r, cidx] = v[r]
        Tv = Vmat.T * T2 * Vmat
        ev = mp.eigsy(Tv, eigvals_only=True)
        top = max(ev[i] for i in range(dimV))
        thr = mu * p * mp.mpf(4) ** (1 - p)
        print(f"   p={p:2d}: (2) RQ(test f) = {mp.nstr(rq, 4)} <= bound {mp.nstr(bound, 4)}: {rq <= bound};"
              f" lambda_min > bound? {lam_gt_bound} (claim False)."
              f" (3) dim V = {dimV} >= ceil(p/2) = {math.ceil(p / 2)}; max RQ on V = {mp.nstr(top, 4)}"
              f" <= mu p 4^(1-p) = {mp.nstr(thr, 4)}: {top <= thr}")


def check_lemma51():
    print("(4) Lemma 5.1: mu(E_t)/mu(E) at t = d_L/(n+1)  (claim < 1/2), exact grid")
    for (n, Q, L, M, centred) in [(3, 8, 2, 16, False), (3, 8, 2, 16, True), (4, 10, 3, 16, False), (8, 18, 2, 12, True)]:
        g = Q // (n + 1)  # rho = 1/(n+1) requires (n+1) | Q
        assert g * (n + 1) == Q
        unit = n + 1  # grid refinement so that t = d_L/(n+1) is a whole number of cells
        size = M * Q ** (L - 1) * Q * unit  # d_L = Q*unit cells? use d_L = unit * Q cells
        dL = unit * Q
        x = np.arange(size)
        inE = np.ones(size, dtype=bool)
        for j in range(1, L + 1):
            dj = dL * Q ** (L - j)
            r = x % dj
            if centred:
                lo = (dj - g * dj // Q) // 2
                hole = (r >= lo) & (r < lo + g * dj // Q)
            else:
                hole = r < g * dj // Q
            inE &= ~hole
        muE = inE.sum()
        t = dL // (n + 1)
        Et = inE.copy()
        for k in range(1, n + 1):
            tmp = np.zeros(size, dtype=bool)
            tmp[: size - k * t] = inE[k * t:]
            Et &= tmp
        d1 = dL * Q ** (L - 1)
        print(f"   n={n}, Q={Q}, L={L}, M={M}, {'centred' if centred else 'left'}: d_1 < mu/2: {d1 < muE / 2};"
              f" mu(E_t)/mu(E) = {Et.sum() / muE:.4f}")


if __name__ == "__main__":
    check_lemma24()
    check_prop23_41([3, 5, 7, 11, 13])
    check_lemma51()
