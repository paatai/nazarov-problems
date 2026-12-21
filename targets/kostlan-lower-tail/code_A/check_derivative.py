"""Numerical check of Lemma 7.2 (constructor_A.md): tangential derivatives of the remainder kernel.

Curated by Paata Ivanisvili.

For c = e_0, a = e_1 and x(t) = c + t a / sqrt(n), the quantity
    V_k(n, r) = || d^k/dt^k Phi_{x(t)} |_{t=0} ||_H^2 = E_tilted | d^k/dt^k [Phi_{x(t)}(z) / phi_c(z)] |_{t=0} |^2
is the variance of the k-th rescaled tangential derivative of G_r at c (Lemma 6.2). Lemma 7.2 claims
V_k(n, r) <= C_m exp(-r^2/32) uniformly in n >= 12, for k <= 3. Here k = 1, 2 are estimated by Monte Carlo under the tilted law,
with derivatives in t taken by central finite differences (independent of the derivative formulas used in the proof).
[numerical] evidence only.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 check_derivative.py
"""
import numpy as np

from check_truncation import chi, top_eigvec, sample_tilted


def ratio_field(t, n, r, z, w, l):
    """Phi_{x(t)}(z) / phi_c(z) for x(t) = e_0 + t e_1 / sqrt(n) (complex, one value per sample)."""
    x = np.zeros(z.shape[1])
    x[0] = 1.0
    x[1] = t / np.sqrt(n)
    xz = z.conj() @ x  # x . conj(z)
    poly = np.exp(n * np.log(xz / w.conj()))  # (x . conj z / c . conj z)^n, principal branch is fine near t = 0
    xh = x / np.linalg.norm(x)
    cos2 = (l @ xh) ** 2
    kappa = n * (1.0 - cos2) / r ** 2
    return poly * (1.0 - chi(kappa))


def derivative_variances(n, m, r, N=100000, h=1e-3, seed=0):
    z, w, zeta = sample_tilted(n, m, N)
    l = top_eigvec(z)
    f = {s: ratio_field(s * h, n, r, z, w, l) for s in (-1, 0, 1)}
    d1 = (f[1] - f[-1]) / (2 * h)
    d2 = (f[1] - 2 * f[0] + f[-1]) / h ** 2
    return np.mean(np.abs(d1) ** 2), np.mean(np.abs(d2) ** 2), np.mean(np.abs(f[0]) ** 2)


if __name__ == "__main__":
    for m in (2, 3):
        print(f"m={m}: V_0 = Var G_r, V_1, V_2 = variances of rescaled tangential derivatives of G_r at a point")
        for n in (100, 1000, 10000):
            for r in (1.0, 2.0, 3.0, 4.0):
                if 4 * r * r > n:
                    continue
                v1, v2, v0 = derivative_variances(n, m, r)
                print(f"    n={n:6d} r={r:3.1f}: V_0~{v0:.2e}  V_1~{v1:.2e}  V_2~{v2:.2e}   exp(-r^2/32)={np.exp(-r * r / 32):.2e}")
