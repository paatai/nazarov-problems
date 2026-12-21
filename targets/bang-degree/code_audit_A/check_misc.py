"""Hostile audit A, target bang-degree: small checks (evidence only, not a proof).

(a) NSV Theorem B, read literally, fails when the Bang degree is 0; the form with any integer n >= max(n_f, 1) holds here.
(b) Without log-convexity N145 is trivial: M'_j = W_j (j even), M'_j = max(W_j, e W_{j+1}) (j odd) gives a Bang-sum term
    >= e at every even index, so N_{M'}(e^-L) <= floor(L) + 1 <= n_f + 1. Illustrated with an arbitrary positive W.
(c) Prop. 5.5 shift identity S_{A_{+1}}(L', N) = S_A(L'+1, N+1), hence N_{A_{+1}}(e^-L') = N_A(e^-(L'+1)) - 1.
"""
import math

import numpy as np

E = math.e
rng = np.random.default_rng(55)


def bang_N(inv_ratios, L, theta=E):
    """inv_ratios[j-1] = M_{j-1}/M_j (j >= 1). Largest N with sum_{L<j<=N} inv_ratios[j-1] < theta."""
    m = int(math.floor(L))
    s, N = 0.0, m
    for j in range(m + 1, len(inv_ratios) + 1):
        s += inv_ratios[j - 1]
        if s >= theta:
            return N
        N = j
    raise RuntimeError("increase length")


def part_a():
    A = lambda j: j / E  # A(1) = 1/e, gamma = 1
    inv = np.array([1 / A(j) for j in range(1, 200)])
    x = np.linspace(0, 1, 100001)
    f = 0.5 + 0.3 * x
    norm_I = np.max(np.abs(f))
    nf = bang_N(inv, math.log(1 / norm_I))
    norm_E = np.max(np.abs(f[x <= 0.1]))
    print(f"(a) A(j) = j/e, f = 1/2 + 0.3x: |f'| = 0.3 <= M_1 = 1/e = {1 / E:.4f}; ||f||_[0,1] = {norm_I:.3f}, n_f = {nf};")
    print(f"    literal (1.8) with exponent 2 n_f = 0 would give ||f||_[0,1] <= ||f||_[0,0.1] = {norm_E:.3f}: false.")
    n = max(nf, 1)
    Gam = 4 * math.exp(4 + 1.0)
    rhs = (Gam * 1.0 / 0.1) ** (2 * n) * norm_E
    print(f"    form with n = max(n_f,1) = {n}: (Gamma(2n)|I|/|E|)^(2n) ||f||_E = {rhs:.3e} >= {norm_I:.3f}: {rhs >= norm_I}")


def part_b():
    for trial in range(3):
        W = np.exp(np.cumsum(rng.uniform(0.0, 3.0, 400)))  # W_1..W_400 arbitrary positive
        W = np.concatenate([[1.0], W])
        Mp = W.copy()
        for j in range(1, len(W) - 1, 2):
            Mp[j] = max(W[j], E * W[j + 1])
        inv = Mp[:-2] / Mp[1:-1]  # M'_{j-1}/M'_j for j = 1..len-2
        worst = max(bang_N(inv, L) - math.floor(L) for L in np.linspace(0, 300, 1201))
        print(f"(b) trial {trial}: M' >= W: {bool(np.all(Mp >= W))}; max_L [N_M'(e^-L) - floor(L)] = {worst} (<= 1)")


def part_c():
    bad = 0
    for _ in range(200):
        A = np.sort(np.exp(rng.uniform(-1, 4, 400)))
        Ap1 = A[1:]
        Lp = rng.uniform(0, 100)
        n1 = bang_N(1 / Ap1, Lp)
        n0 = bang_N(1 / A, Lp + 1)
        bad += (n1 != n0 - 1)
    print(f"(c) N_(A_+1)(e^-L') = N_A(e^-(L'+1)) - 1 on 200 random non-decreasing A, random L': mismatches = {bad}")


if __name__ == "__main__":
    import contextlib
    import io

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        part_a()
        part_b()
        part_c()
    s = buf.getvalue()
    print(s, end="")
    with open(__file__.replace(".py", "_out.txt"), "w") as fh:
        fh.write(s)
