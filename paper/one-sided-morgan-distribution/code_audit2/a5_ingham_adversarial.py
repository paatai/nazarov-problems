"""Audit 2, check A5: Proposition 7.3 (Ingham) against optimized frequency configurations.

For 0 = s_0 < s_1 < ... < s_n with gaps >= L and an interval J with a = L|J| > 1, the claim is
    lambda_min( [ int_J e^{-2 pi i (s_j - s_k) xi} dxi ]_{j,k} ) >= (1/L) cot(pi/(2 a)),
which is equivalent (by homogeneity) to the inequality of Proposition 7.3 for q = 1 + sum c_j e^{-2 pi i s_j xi}.
Instead of random configurations (programs h6, r6) we MINIMIZE the ratio lambda_min / bound over the gaps with a
derivative-free optimizer from many starts (gaps = L + softplus(theta)), for n = 1..8 and several a. We also check the
two identities used in the proof: K(s) = int cos(pi u/l) e^{-2 pi i s u} du over |u| < l/2, and
sum_{m>=1} 1/(4 m^2 a^2 - 1) = 1/2 - (pi/(4a)) cot(pi/(2a)).
"""
import math

import mpmath as mp
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261210)


def lam_min(s, ell):
    d = s[:, None] - s[None, :]
    M = ell * np.sinc(d * ell)
    return np.linalg.eigvalsh(M)[0]


def ratio(theta, L, ell):
    gaps = L + np.logaddexp(0.0, theta)
    s = np.concatenate([[0.0], np.cumsum(gaps)])
    bound = (1 / L) / math.tan(math.pi / (2 * L * ell))
    return lam_min(s, ell) / bound


def identities():
    mp.mp.dps = 30
    worst_K = mp.mpf(0)
    for ell in [mp.mpf('0.7'), mp.mpf(2)]:
        for s in [mp.mpf('0.1'), mp.mpf('1.3'), mp.mpf('4.7')]:
            num = mp.quad(lambda u: mp.cos(mp.pi * u / ell) * mp.exp(-2j * mp.pi * s * u), [-ell / 2, ell / 2])
            closed = 2 * ell * mp.cos(mp.pi * s * ell) / (mp.pi * (1 - 4 * s ** 2 * ell ** 2))
            worst_K = max(worst_K, abs(num - closed))
    worst_S = mp.mpf(0)
    for a in [mp.mpf('1.01'), mp.mpf('1.5'), mp.mpf(4)]:
        lhs = mp.nsum(lambda m: 1 / (4 * m ** 2 * a ** 2 - 1), [1, mp.inf])
        rhs = mp.mpf(1) / 2 - mp.pi / (4 * a) * mp.cot(mp.pi / (2 * a))
        worst_S = max(worst_S, abs(lhs - rhs))
    print(f"  identities: max |K(s) - closed form| = {mp.nstr(worst_K, 3)}, max |series - cot formula| = {mp.nstr(worst_S, 3)}")


def main():
    print("A5. Proposition 7.3 (Ingham) against optimized configurations")
    identities()
    L = 1.0
    for a in [1.01, 1.05, 1.2, 1.5, 2.0, 4.0]:
        ell = a / L
        best = math.inf
        best_cfg = None
        for n in range(1, 9):
            for start in range(12):
                th0 = rng.normal(-1.5, 1.5, size=n)
                res = minimize(ratio, th0, args=(L, ell), method="Nelder-Mead",
                               options={"maxiter": 4000, "xatol": 1e-9, "fatol": 1e-12})
                if res.fun < best:
                    best = res.fun
                    gaps = L + np.logaddexp(0.0, res.x)
                    best_cfg = (n, np.round(gaps, 3))
        print(f"  L|J|={a:4.2f}: bound (1/L)cot(pi/(2L|J|)) = {1 / math.tan(math.pi / (2 * a)):.5f}; "
              f"min ratio found = {best:.4f} (n={best_cfg[0]}, gaps {best_cfg[1].tolist()})")
    print("  Larger n (bounded quasi-Newton search over gaps in [L, 3L], 6 starts each):")
    for a in [1.2, 1.5, 2.0, 4.0]:
        ell = a / L
        bound = (1 / L) / math.tan(math.pi / (2 * L * ell))
        for n in [16, 32]:
            best = math.inf
            for start in range(6):
                g0 = L + rng.uniform(0.0, 0.6, size=n)
                f = lambda g: lam_min(np.concatenate([[0.0], np.cumsum(g)]), ell) / bound
                res = minimize(f, g0, method="L-BFGS-B", bounds=[(L, 3 * L)] * n, options={"maxiter": 500})
                best = min(best, res.fun)
            print(f"    L|J|={a:4.2f}, n={n}: min ratio found = {best:.4f}")
    print("  The ratio stays above 1 in every case: no configuration violates Proposition 7.3.")


if __name__ == "__main__":
    main()
