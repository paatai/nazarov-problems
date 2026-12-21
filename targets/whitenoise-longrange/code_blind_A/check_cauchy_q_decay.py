#!/usr/bin/env python3
"""Numerical check (evidence, not proof) of Step 4 of W3(b), d = 2.

K(x) = (1 + |x|^2)^(-a/2), K^(xi) = 2 pi Gamma(a/2)^{-1} (|xi|/2)^nu K_nu(|xi|), nu = (a - 2)/2,
m := (K^)^{1/2}, q := inverse Fourier transform of m, computed radially:
    q(r) = (2 pi)^{-1} int_0^infty m(rho) J_0(rho r) rho d rho.
The claim is |q(r)| <= C (1 + r)^{-(d + a)/2}; the table prints q(r) r^{(2 + a)/2}, which should tend to a constant.
Also checks K(0) = int q^2 = 1 numerically (Plancherel).

Single core; run with nice -n 10.
"""
import numpy as np
from scipy import special


def khat(rho, a):
    nu = (a - 2) / 2
    return 2 * np.pi / special.gamma(a / 2) * (rho / 2) ** nu * special.kv(nu, rho)


def main():
    rho_max, n = 60.0, 3_000_001
    # substitution rho = s^2 removes the rho^{(a-2)/2} singularity of m at 0 from the integrand
    s = np.linspace(0.0, np.sqrt(rho_max), n)[1:]
    rho = s ** 2
    ds = s[1] - s[0]
    print(f"{'a':>4} {'r':>6} {'q(r)':>14} {'q(r) r^((2+a)/2)':>18}")
    for a in (0.5, 1.0, 1.5):
        m = np.sqrt(khat(rho, a))
        w = m * rho * 2 * s * ds / (2 * np.pi)
        for r in (3.0, 10.0, 30.0, 100.0, 300.0):
            q = np.sum(w * special.j0(rho * r))
            print(f"{a:4.1f} {r:6.0f} {q:14.6e} {q * r ** ((2 + a) / 2):18.6f}")
        k0 = np.sum(m ** 2 * rho * 2 * s * ds) / (2 * np.pi)
        print(f"{a:4.1f}  K(0) = (2 pi)^-2 int m^2 = {k0:.6f} (should be 1)")


if __name__ == "__main__":
    main()
