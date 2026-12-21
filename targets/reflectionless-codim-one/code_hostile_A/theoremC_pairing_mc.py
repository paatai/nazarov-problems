"""Hostile audit A: Step 2 of the proof of Theorem C (constructor_A.md, section 4), evidence only.

For a finite rotation-invariant mu = sum_k m_k sigma_{r_k} (sigma_r = normalized surface measure on S_r) and
f_i(x) = x_i phi(|x|), the JN19 pairing reduces (psi = 1 on supp mu) to
    S := sum_i <T^i(f_i mu), 1> = (1/2) iint K_s(x-y) . [y phi(|y|) - x phi(|x|)] dmu(x) dmu(y).
Claimed:  S = iint phi(rho) J(r, rho) dnu(r) dnu(rho)  (nu = radial marginal, J(r,r) = -(1/2) D_s(r)),
and S < 0 for phi >= 0 not vanishing on supp nu, 0 < s <= d-1.
Here S is estimated by Monte Carlo straight from the double integral (no reduction used), and compared with
the formula, J from the t-variable quadrature of shell_potential_check.py.
"""
import math

import mpmath as mp
import numpy as np

from shell_potential_check import J_diag, J_field_t


def sphere(rng, n, d, r):
    x = rng.standard_normal((n, d))
    return x * (r / np.linalg.norm(x, axis=1, keepdims=True))


def S_mc(d, s, radii, masses, phi, n=2_000_000, chunks=4, seed=7):
    rng = np.random.default_rng(seed)
    total, var = 0.0, 0.0
    for k, (rk, mk) in enumerate(zip(radii, masses)):
        for l, (rl, ml) in enumerate(zip(radii, masses)):
            vals_sum = vals_sq = 0.0
            for _ in range(chunks):
                x = sphere(rng, n // chunks, d, rk)
                y = sphere(rng, n // chunks, d, rl)
                D = x - y
                dist = np.linalg.norm(D, axis=1)
                integrand = 0.5 * np.einsum("ij,ij->i", D, y * phi(rl) - x * phi(rk)) * dist ** (-s - 1)
                vals_sum += integrand.sum()
                vals_sq += (integrand ** 2).sum()
            mean = vals_sum / n
            total += mk * ml * mean
            var += (mk * ml) ** 2 * max(vals_sq / n - mean ** 2, 0.0) / n
    return total, math.sqrt(var)


def S_formula(d, s, radii, masses, phi):
    tot = mp.mpf(0)
    for rk, mk in zip(radii, masses):
        for rl, ml in zip(radii, masses):
            J = J_diag(mp.mpf(rl), d, mp.mpf(s)) if rk == rl else J_field_t(mp.mpf(rk), mp.mpf(rl), d, mp.mpf(s))
            tot += mk * ml * phi(rl) * J
    return float(tot)


def main():
    radii = (0.5, 1.0, 1.7, 3.0)
    masses = (1.0, 2.0, 0.7, 1.5)
    phis = {"exp(-(rho-1.2)^2)": lambda r: math.exp(-(r - 1.2) ** 2),
            "1{rho in [0.8, 2]} (vanishes on two shells)": lambda r: 1.0 if 0.8 <= r <= 2.0 else 0.0}
    for d, s in ((2, 0.5), (3, 1.5), (3, 2.0), (4, 2.5), (4, 3.0)):
        for name, phi in phis.items():
            m, e = S_mc(d, s, radii, masses, phi)
            F = S_formula(d, s, radii, masses, phi)
            tag = "  [s = d-1]" if s == d - 1 else ""
            print(f"d={d} s={s} phi={name}: S_MC = {m:+.5f} +- {e:.5f}   formula = {F:+.6f}{tag}")


if __name__ == "__main__":
    main()
