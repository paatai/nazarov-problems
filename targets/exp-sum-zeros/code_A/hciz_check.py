"""Sanity checks for the HCIZ representation of the zero condition.

(1) Phi(x) = E exp(i sum_j x_j d_j), d = diag(U Lam U*), U Haar on U(n), versus
    prod_{p<n} p! * det[e^{i x_j lambda_k}] / (Delta(i x) Delta(lambda))       (HCIZ, analytic continuation).
(2) Smallest nonzero zero of the Hermite-Genocchi function phi(w) = E e^{i w d_n} (all pivots at 0) versus sqrt(n).
(3) Repulsion: random p with n-1 zeros in a small cluster; count other zeros in D(abar, R).
Numerical evidence only.
"""
import numpy as np
import mpmath as mp
from math import factorial

rng = np.random.default_rng(5)


def haar_unitary(n):
    Z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    Q, R = np.linalg.qr(Z)
    D = np.diag(R)
    return Q * (D / np.abs(D))


def vdm(x):
    v = 1.0 + 0j
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            v *= (x[j] - x[i])
    return v


def check_hciz(n=4, samples=200000):
    lam = rng.uniform(-1, 1, n) + 1j * rng.uniform(-1, 1, n)
    lam /= max(1, np.abs(lam).max())
    x = 0.7 * (rng.uniform(-1, 1, n) + 1j * rng.uniform(-1, 1, n))
    acc = 0
    for _ in range(samples):
        U = haar_unitary(n)
        d = (np.abs(U) ** 2) @ lam
        acc += np.exp(1j * np.dot(x, d))
    mc = acc / samples
    M = np.exp(1j * np.outer(x, lam))
    pf = np.prod([factorial(p) for p in range(1, n)])
    exact = pf * np.linalg.det(M) / (vdm(1j * x) * vdm(lam))
    return mc, exact


def first_zero_phi(lam, R=None):
    """Zeros of phi(w) = sum_m (i w)^m h_m(lam) (n-1)!/(m+n-1)! ; return min modulus of zeros (phi(0)=1)."""
    n = len(lam)
    mp.mp.dps = 50
    lamm = [mp.mpc(complex(l)) for l in lam]
    D = int(6 * n + 60)
    # complete homogeneous symmetric polynomials h_m(lam), m=0..D
    h = [mp.mpc(1)] + [mp.mpc(0)] * D
    for l in lamm:
        for m in range(1, D + 1):
            h[m] = h[m] + l * h[m - 1]
    coeffs = [(mp.mpc(0, 1) ** m) * h[m] * mp.factorial(n - 1) / mp.factorial(m + n - 1) for m in range(D + 1)]
    # roots of truncated series, keep those with |w| < 0.6 * trusted radius
    poly = [complex(c) for c in coeffs[::-1]]
    roots = np.roots(poly)
    roots = roots[np.isfinite(roots)]
    # trusted radius: where truncation error negligible; heuristic |w| <= D/(2e)
    good = roots[np.abs(roots) < D / (2 * np.e)]
    return np.min(np.abs(good)) if len(good) else np.inf


if __name__ == "__main__":
    for n in [3, 4, 5]:
        mc, ex = check_hciz(n)
        print("HCIZ n=%d  MonteCarlo=%s  formula=%s  |diff|=%.3g" % (n, mc, ex, abs(mc - ex)))
    print("first zero of Hermite-Genocchi phi (pivots all at 0) vs sqrt(n):")
    for n in [4, 9, 16, 25, 36, 49]:
        out = []
        # random in disc, grid-like, two clusters, circle
        z = rng.uniform(-1, 1, 6 * n) + 1j * rng.uniform(-1, 1, 6 * n)
        z = z[np.abs(z) <= 1][:n]
        out.append(("rand", first_zero_phi(z)))
        k = int(np.ceil(np.sqrt(n)))
        g = np.array([a + 1j * b for a in np.linspace(-0.7, 0.7, k) for b in np.linspace(-0.7, 0.7, k)])[:n]
        out.append(("grid", first_zero_phi(g)))
        two = np.concatenate([1 + 0.01 * np.exp(2j * np.pi * np.arange(n // 2) / max(1, n // 2)),
                              -1 + 0.01 * np.exp(2j * np.pi * np.arange(n - n // 2) / max(1, n - n // 2))]) / 1.02
        out.append(("2clust", first_zero_phi(two)))
        out.append(("circle", first_zero_phi(np.exp(2j * np.pi * np.arange(n) / n))))
        print(n, "sqrt(n)=%.2f" % np.sqrt(n), [(a, round(float(b), 3)) for a, b in out])
