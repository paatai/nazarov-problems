"""Hostile audit B (evidence only): direct numerical tests of Lemma 2.1 and Proposition 3.1 of constructor_B.md.

(A) Lemma 2.1.  T v = e^{-Phi(r z)} [P(theta)(e^Phi v)](r z).  We compute the norm of T restricted to polynomials of degree < L
    (a lower bound for ||T||, increasing in L) and compare with the claimed bound 1.47 (K + d/(kappa s))^d e^{1.07 kappa s Lambda_1}.

(B) Proposition 3.1.  For a fixed entire Phi and a head k_1<...<k_n<N, the best constant
        X = sup{ |B(0)| : h = e^Phi u has the head structure, ||u||_2 <= 1 }
    is computable exactly: (e^Phi u)_{<=N} depends only on u_{<=N}, the map is lower-triangular Toeplitz with inverse
    Toeplitz(e^{-Phi}), hence
        X = |e^{Phi(0)}| / dist( e_N , span{ (z^{k_j} e^{-Phi})_{<=N} } ).
    We compare X with min over (T_0, r_0) of the bound of Proposition 3.1, for the weight of Theorem 1 and for random
    polynomial weights, over many heads (lacunary, dense, one-scale, random, mixed).

Run: OMP_NUM_THREADS=1 python3 stage_and_criterion.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math

import mpmath as mp
import numpy as np

rng = np.random.default_rng(20261208)


def exp_poly_coeffs(phi, nterms):
    """Taylor coefficients of exp(Phi), Phi polynomial with coefficients phi[0..D], via (p+1)F_{p+1} = sum (j+1)phi_{j+1}F_{p-j}."""
    D = len(phi) - 1
    F = np.zeros(nterms, dtype=complex)
    F[0] = np.exp(phi[0])
    dphi = np.array([(j + 1) * phi[j + 1] for j in range(D)], dtype=complex)
    for p in range(nterms - 1):
        jmax = min(D - 1, p)
        F[p + 1] = np.dot(dphi[: jmax + 1], F[p - np.arange(jmax + 1)]) / (p + 1)
    return F


def thm1_phi(mu, M, alpha=0.0):
    """Phi(z) = -(mu/8)(1 + e^{-2 pi i alpha} z^M)^2 as a coefficient vector."""
    a = np.exp(-2j * np.pi * alpha)
    phi = np.zeros(2 * M + 1, dtype=complex)
    phi[0] += -mu / 8
    phi[M] += -mu / 4 * a
    phi[2 * M] += -mu / 8 * a * a
    return phi


def poly_eval(phi, z):
    out = np.zeros_like(z, dtype=complex)
    for c in phi[::-1]:
        out = out * z + c
    return out


def dpoly(phi):
    return np.array([(j + 1) * phi[j + 1] for j in range(len(phi) - 1)], dtype=complex)


def Lambda1(phi, ngrid=1 << 14):
    z = np.exp(2j * np.pi * np.arange(ngrid) / ngrid)
    return np.abs(poly_eval(dpoly(phi), z)).max() * (1 + 1e-9)


def sup_re_disc(phi, r0, ngrid=1 << 13):
    z = r0 * np.exp(2j * np.pi * np.arange(ngrid) / ngrid)
    return poly_eval(phi, z).real.max()


# ------------------------------------------------------------------ (A) Lemma 2.1
def lemma21_norm(phi, roots, s, L, Pmax):
    r = 1 - s
    E = exp_poly_coeffs(phi, Pmax)
    Em = exp_poly_coeffs(-phi, Pmax) * r ** np.arange(Pmax)  # coefficients of e^{-Phi(r z)}
    p = np.arange(Pmax)
    Pp = np.ones(Pmax)
    for k in roots:
        Pp = Pp * (p - k)
    diag = Pp * r**p
    # matrix of v -> e^Phi v (Pmax x L), then diag, then convolution with Em
    Aphi = np.zeros((Pmax, L), dtype=complex)
    for k in range(L):
        Aphi[k:, k] = E[: Pmax - k]
    Y = diag[:, None] * Aphi
    # convolution: (Tv)_q = sum_j Em_j Y_{q-j}; do it by FFT column-wise
    nfft = 1 << int(math.ceil(math.log2(2 * Pmax)))
    out = np.fft.ifft(np.fft.fft(Y, nfft, axis=0) * np.fft.fft(Em, nfft)[:, None], axis=0)[:Pmax]
    return np.linalg.svd(out, compute_uv=False)[0]


def run_A():
    print("=== (A) Lemma 2.1: ||T|| on polynomials of degree < L versus the claimed bound ===")
    print(f"{'M':>2} {'mu':>5} {'s':>5} {'roots':>16} {'L':>4} {'||T||_L':>12} {'bound':>12} {'ratio':>9}")
    worstA = 0.0
    cases = [
        (1, 10.0, 0.5, [0]), (1, 10.0, 0.25, [0, 3]), (1, 40.0, 0.1, [2]), (2, 40.0, 0.1, [0, 1, 5]),
        (3, 20.0, 0.05, [7]), (1, 80.0, 0.2, [0, 2]), (4, 30.0, 0.25, [1]), (2, 60.0, 0.5, [0, 1, 2, 3]),
    ]
    for (M, mu, s, roots) in cases:
        phi = thm1_phi(mu, M, alpha=0.3)
        d = len(roots)
        K = max(roots)
        lam1 = Lambda1(phi)
        bound = 1.47 * (K + d / (0.25 * s)) ** d * math.exp(1.07 * 0.25 * s * lam1)
        Pmax = int(min(6000, 60 / s + 400))
        vals = []
        for L in (60, 120, 240):
            vals.append(lemma21_norm(phi, roots, s, L, Pmax))
        worstA = max(worstA, vals[-1] / bound)
        print(f"{M:>2} {mu:>5.0f} {s:>5.2f} {str(roots):>16} {240:>4} {vals[-1]:>12.4e} {bound:>12.4e} {vals[-1]/bound:>9.2e}"
              f"   (L=60,120: {vals[0]:.4e}, {vals[1]:.4e})")
    print(f"max ratio ||T||_L / bound = {worstA:.3e}  ->", "PASS" if worstA <= 1 else "FAIL")


# ------------------------------------------------------------------ (B) Proposition 3.1
def best_X(phi, ks, N):
    """X = |e^{Phi(0)}| / dist(e_N, span{(z^k e^{-Phi})_{<=N}}), computed with column normalisation + Householder QR."""
    Em = exp_poly_coeffs(-phi, N + 1)
    cols = []
    for k in ks:
        c = np.zeros(N + 1, dtype=complex)
        c[k:] = Em[: N + 1 - k]
        cols.append(c / np.linalg.norm(c))
    eN = np.zeros(N + 1, dtype=complex)
    eN[N] = 1.0
    A = np.column_stack(cols + [eN])
    R = np.linalg.qr(A, mode="r")
    dist = abs(R[-1, -1])
    return abs(np.exp(phi[0])) / dist, dist


def best_X_mp(phi, ks, N, dps=60):
    """Same quantity in multiprecision (Gram-Schmidt twice), for cross-checks."""
    mp.mp.dps = dps
    D = len(phi) - 1
    ph = [mp.mpc(complex(-c)) for c in phi]
    F = [mp.mpc(0)] * (N + 1)
    F[0] = mp.exp(ph[0])
    dph = [(j + 1) * ph[j + 1] for j in range(D)]
    for p in range(N):
        acc = mp.mpc(0)
        for j in range(min(D - 1, p) + 1):
            acc += dph[j] * F[p - j]
        F[p + 1] = acc / (p + 1)
    basis = []
    for k in ks:
        v = [mp.mpc(0)] * k + F[: N + 1 - k]
        for _ in range(2):
            for q in basis:
                ip = mp.fsum(mp.conj(qq) * vv for qq, vv in zip(q, v))
                v = [vv - ip * qq for vv, qq in zip(v, q)]
        nv = mp.sqrt(mp.fsum(abs(vv) ** 2 for vv in v))
        basis.append([vv / nv for vv in v])
    e = [mp.mpc(0)] * N + [mp.mpc(1)]
    for _ in range(2):
        for q in basis:
            ip = mp.fsum(mp.conj(qq) * ee for qq, ee in zip(q, e))
            e = [ee - ip * qq for ee, qq in zip(e, q)]
    dist = mp.sqrt(mp.fsum(abs(ee) ** 2 for ee in e))
    return float(abs(mp.exp(mp.mpc(complex(phi[0])))) / dist)


def prop31_bound(phi, ks, N, lam1, supre_fun, r0_grid):
    """min over T_0 in {0} U {m_j} and r_0 in r0_grid of the bound of Proposition 3.1 (with ||u|| = 1)."""
    m = np.array([N - k for k in ks], dtype=float)
    best = math.inf
    arg = None
    for T0 in [0.0] + sorted(set(m.tolist())):
        far = m[m > T0]
        stage = len(far) * math.log(100) + 0.27 * lam1 * float(np.sum(1 / far))
        if T0 == 0:
            # target at position 0 after the stages: |w(0)| <= e^{Re Phi(0)} ||v||  (limit r_0 -> 0)
            val = phi[0].real + stage
            if val < best:
                best, arg = val, (T0, 0.0)
            continue
        for r0 in r0_grid:
            val = -T0 * math.log(r0) + supre_fun(r0) + stage
            if val < best:
                best, arg = val, (T0, r0)
    return best, arg


def heads_family(n, N, rng):
    fams = {}
    if 2**n < N:
        fams["lacunary N-2^j"] = sorted(N - 2**j for j in range(1, n + 1))
    fams["dense N-1..N-n"] = list(range(N - n, N))
    fams["one-scale [0,n)"] = list(range(n))
    fams["random"] = sorted(rng.choice(N, size=n, replace=False).tolist())
    half = n // 2
    fams["mixed dense+lacunary"] = sorted(set(list(range(N - half, N)) + [N - 3**j for j in range(2, n - half + 2) if 3**j < N]))
    return fams


def run_B():


    print()
    print("=== (B) Proposition 3.1: exact best constant X versus min over (T_0, r_0) of the bound ===")
    r0_grid = np.concatenate([np.linspace(0.01, 0.99, 99), 1 - np.logspace(-4, -2, 20)])
    worstB = -math.inf
    rows = 0
    for (M, mu) in [(1, 8.0), (1, 24.0), (1, 48.0), (2, 24.0), (3, 24.0), (5, 16.0)]:
        phi = thm1_phi(mu, M, alpha=0.21)
        lam1 = Lambda1(phi)
        supre = lambda r0, phi=phi: sup_re_disc(phi, r0)
        for n in (1, 2, 3, 4, 6):
            for N in (40, 130, 400):
                for name, ks in heads_family(n, N, rng).items():
                    if len(ks) == 0 or len(set(ks)) != len(ks):
                        continue
                    X, dist = best_X(phi, ks, N)
                    lb, arg = prop31_bound(phi, ks, N, lam1, supre, r0_grid)
                    gap = math.log(X) - lb
                    worstB = max(worstB, gap)
                    rows += 1
                    if rows % 23 == 0 or gap > -1:
                        print(f"M={M} mu={mu:>4.0f} n={len(ks)} N={N:>3} {name:>22}: log X = {math.log(X):9.3f}, "
                              f"log bound = {lb:9.3f} (T0={arg[0]:.0f}, r0={arg[1]:.3f}), log(X/bound) = {gap:8.3f}")
    print(f"{rows} (weight, head) pairs; max log(X / bound) = {worstB:.3f} ->", "PASS" if worstB <= 0 else "FAIL")

    # cross-check of best_X with multiprecision on a few cases
    print()
    print("=== cross-check of X (double precision vs 60-digit Gram-Schmidt) ===")
    for (M, mu, ks, N) in [(1, 24.0, [126, 124, 120, 112], 128), (2, 48.0, [0, 5, 30], 64), (1, 48.0, [60, 61, 62, 63], 64)]:
        phi = thm1_phi(mu, M, alpha=0.21)
        X, _ = best_X(phi, sorted(ks), N)
        Xm = best_X_mp(phi, sorted(ks), N)
        print(f"M={M} mu={mu} head={sorted(ks)} N={N}: X(double) = {X:.10e}, X(mp) = {Xm:.10e}, rel.diff = {abs(X-Xm)/Xm:.1e}")

    # random polynomial weights (Proposition 3.1 is claimed for every entire Phi)
    print()
    print("=== (B') random polynomial weights Phi (degree <= 6), random and structured heads ===")
    worstC = -math.inf
    for trial in range(120):
        deg = int(rng.integers(1, 7))
        scale = float(rng.choice([1.0, 4.0, 12.0]))
        phi = scale * (rng.standard_normal(deg + 1) + 1j * rng.standard_normal(deg + 1)) / np.sqrt(deg + 1)
        lam1 = Lambda1(phi)
        supre = lambda r0, phi=phi: sup_re_disc(phi, r0, ngrid=2048)
        n = int(rng.integers(1, 6))
        N = int(rng.choice([20, 70, 200]))
        fam = heads_family(n, N, rng)
        name = list(fam.keys())[int(rng.integers(len(fam)))]
        ks = fam[name]
        X, _ = best_X(phi, ks, N)
        lb, arg = prop31_bound(phi, ks, N, lam1, supre, np.linspace(0.02, 0.98, 49))
        gap = math.log(X) - lb
        worstC = max(worstC, gap)
        if trial % 20 == 0:
            print(f"trial {trial:3d}: deg={deg} scale={scale:>4.0f} Lambda1={lam1:7.2f} n={len(ks)} N={N:>3} {name:>22}: "
                  f"log(X/bound) = {gap:8.3f}")
    print(f"max log(X / bound) over random weights = {worstC:.3f} ->", "PASS" if worstC <= 0 else "FAIL")


if __name__ == "__main__":
    run_A()
    run_B()
