"""
Curated by Paata Ivanisvili

Numerical test of Theorems 1, 2, 3 (setting (S)) by solving the extremal problem

    V^2 = max |h_N|^2   subject to  sum |h_k|^2 <= 1,  int_F |h|^2 <= rho^2,
                                    h_k = 0 for k < N with N-k not in K,

over polynomials of degree <= D.  By duality for two Hermitian quadratic constraints

    V^2 = min_{0 <= mu <= 1}  e_N^* ( mu I + (1-mu) A / rho^2 )^{-1} e_N ,

where A is the Toeplitz matrix of 1_F compressed to the admissible index set.  The truncated value
is a lower bound for the supremum over H^2, so "V > bound" would refute a theorem.

Every value of the right-hand side is an upper bound of V^2 for the truncated problem; to be on the
safe side the maximizing vector is reconstructed as well and its two constraints are evaluated, so
the printed V_attained is really attained by an explicit polynomial (up to rounding).

Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_extremal.py
"""
import math
from functools import reduce

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(20261221)


def cond_G(K):
    K = sorted(K)
    return all(K[j] % reduce(math.gcd, K[j + 1:]) != 0 for j in range(len(K) - 1))


def fourier_indicator_complement(arcs, m):
    """Fourier coefficients (index array m) of the indicator of a union of disjoint arcs (c, l)."""
    out = np.zeros(m.shape, dtype=complex)
    for c, l in arcs:
        out += np.exp(-2j * np.pi * m * c) * l * np.sinc(m * l)
    return out


def extremal(K, N, arcs, rho, D, target=None):
    """Value and maximizer for the coefficient `target` (default N)."""
    idx = np.array(sorted([N - k for k in K]) + list(range(N, D + 1)))
    pos = int(np.where(idx == (N if target is None else target))[0][0])
    diff = idx[:, None] - idx[None, :]
    A = -fourier_indicator_complement(arcs, diff)
    A[np.diag_indices_from(A)] += 1.0
    w, U = eigh(A)
    w = np.clip(w, 0.0, None)
    u2 = np.abs(U[pos, :]) ** 2

    def val(s):
        mu = 1.0 / (1.0 + math.exp(-s))
        return float(np.sum(u2 / (mu + (1.0 - mu) * w / rho ** 2)))

    grid = np.linspace(-40, 40, 161)
    vals = [val(s) for s in grid]
    i = int(np.argmin(vals))
    r = minimize_scalar(val, bounds=(grid[max(i - 1, 0)], grid[min(i + 1, 160)]), method="bounded",
                        options={"xatol": 1e-9})
    mu = 1.0 / (1.0 + math.exp(-r.x))
    vec = U @ (np.conj(U[pos, :]) / (mu + (1.0 - mu) * w / rho ** 2))
    n2 = float(np.vdot(vec, vec).real)
    f2 = float(np.vdot(vec, A @ vec).real)
    scale = max(math.sqrt(n2), math.sqrt(max(f2, 0.0)) / rho)
    return abs(vec[pos]) / scale, math.sqrt(min(r.fun, 1.0))


def random_arcs(beta, q):
    """q disjoint arcs of total length beta."""
    gaps = rng.dirichlet(np.ones(q)) * (1 - beta)
    lens = rng.dirichlet(np.ones(q)) * beta
    arcs, x = [], rng.random()
    for g, l in zip(gaps, lens):
        x += g
        arcs.append(((x + l / 2) % 1.0, l))
        x += l
    return arcs


def periodic_arcs(beta, q):
    return [((j / q) % 1.0, beta / q) for j in range(q)]


def thm1(n, rho, beta):
    return math.sqrt(2) * (3 * n * rho ** (1 - 2 * beta)) ** (1 - beta)


def main():
    print("Part 1: Theorem 1 and Step 1 of its proof, random K with (G)")
    worst = worst_step = 0.0
    count = nontrivial = 0
    while count < 160:
        n = int(rng.integers(1, 6))
        N = int(rng.integers(max(n, 2), 41))
        K = sorted(rng.choice(np.arange(1, N + 1), size=min(n, N), replace=False).tolist())
        if not cond_G(K):
            continue
        n = len(K)
        beta = float(rng.choice([0.02, 0.05, 0.1, 0.2, 0.3, 0.45]))
        rho = float(10 ** rng.uniform(-6, -0.5))
        q = int(rng.choice([1, 2, 3, 5, N, max(K)]))
        arcs = random_arcs(beta, q) if rng.random() < 0.5 else periodic_arcs(beta, q)
        D = N + 120
        Vlow, Vup = extremal(K, N, arcs, rho, D)
        b = thm1(n, rho, beta)
        worst = max(worst, Vup / b)
        nontrivial += b < 1
        for k in K:
            _, cu = extremal(K, N, arcs, rho, D, target=N - k)
            worst_step = max(worst_step, cu / (math.sqrt(8 / 3) * rho ** (1 - 2 * beta)))
        count += 1
    print(f"  {count} samples ({nontrivial} with a bound < 1); max V/bound = {worst:.4f}; "
          f"max |c_j|/(sqrt(8/3) rho^(1-2beta)) = {worst_step:.4f}   (both must be <= 1)")

    print("Part 2: Theorem 2, no element of K divisible by m")
    worst = 0.0
    count = 0
    while count < 120:
        m = int(rng.integers(2, 7))
        N = int(rng.integers(3, 41))
        cand = [k for k in range(1, N + 1) if k % m]
        n = int(rng.integers(1, len(cand) + 1))
        K = sorted(rng.choice(cand, size=n, replace=False).tolist())
        beta = float(rng.uniform(0.02, 0.95) / m)
        rho = float(10 ** rng.uniform(-6, -0.3))
        q = int(rng.choice([1, 2, 3, m, N]))
        arcs = random_arcs(beta, q) if rng.random() < 0.5 else periodic_arcs(beta, q)
        Vlow, Vup = extremal(K, N, arcs, rho, N + 120)
        worst = max(worst, Vup / (math.sqrt(2) * rho ** (1 - m * beta)))
        count += 1
    print(f"  {count} samples; max V/bound = {worst:.4f}")

    print("Part 3: Theorem 3 (combination)")
    worst = 0.0
    count = 0
    while count < 120:
        m = int(rng.integers(2, 5))
        N = int(rng.integers(6, 41))
        n = int(rng.integers(1, N + 1))
        K = sorted(rng.choice(np.arange(1, N + 1), size=n, replace=False).tolist())
        Km = [k for k in K if k % m == 0]
        if not Km or not cond_G(Km):
            continue
        beta = float(rng.uniform(0.02, 0.48) / m)
        rho = float(10 ** rng.uniform(-6, -0.3))
        q = int(rng.choice([1, 2, 3, m, N]))
        arcs = random_arcs(beta, q) if rng.random() < 0.5 else periodic_arcs(beta, q)
        Vlow, Vup = extremal(K, N, arcs, rho, N + 120)
        worst = max(worst, Vup / thm1(len(Km), rho, m * beta))
        count += 1
    print(f"  {count} samples; max V/bound = {worst:.4f}")

    print("Part 4: size of the extremal value; local exponent log V / log rho  (beta = 0.1, one arc)")
    print("   K, N            rho=1e-2   1e-3   1e-4   1e-5   1e-6   | 1-beta, 1-2beta, (1-2b)(1-b)")
    for K, N in [([1], 1), ([2, 4], 4), ([2, 4, 8], 8), ([2, 4, 8, 16], 16), ([1, 2, 3], 3),
                 ([1, 2, 3, 4, 5, 6], 6), ([2, 4, 8, 16, 32], 32)]:
        row = []
        for e in (2, 3, 4, 5, 6):
            Vlow, Vup = extremal(K, N, [(0.0, 0.1)], 10.0 ** (-e), N + 200)
            row.append(math.log(Vlow) / math.log(10.0 ** (-e)))
        print(f"   {str(K):22s} N={N:3d}  " + "  ".join(f"{r:.3f}" for r in row)
              + f"   | 0.9, 0.8, {0.8 * 0.9:.2f}   (G)={cond_G(K)}")

    print("Part 5: gap between attained value and dual value (consistency of the solver)")
    K, N = [2, 4, 8], 9
    Vlow, Vup = extremal(K, N, [(0.0, 0.1), (0.4, 0.05)], 1e-3, 150)
    print(f"  attained {Vlow:.10f}, dual {Vup:.10f}")


if __name__ == "__main__":
    main()
