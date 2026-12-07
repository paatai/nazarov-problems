"""Adversarial test of conjecture A6'': if p in E_n has an (n-1)-fold zero at a, the next zero is at distance
>= j_{(n-1)/2,1} (first positive zero of the Bessel function J_{(n-1)/2}); equality for the confluent two-point
spectrum {+1 (mult n/2), -1 (mult n/2)}.
Minimise over spectra in the closed unit disc the smallest zero modulus of phi(w) = E e^{i w <t,lam>}
(t uniform on the simplex), phi(w) = sum_m (i w)^m h_m(lam) (n-1)!/(m+n-1)!.  Numerical evidence only.
"""
import sys
import numpy as np
from math import lgamma
from scipy.optimize import minimize
from scipy.special import jn_zeros
import mpmath as mp

rng = np.random.default_rng(11)


def first_zero(lam, M=140, R=14.0):
    n = len(lam)
    h = np.zeros(M + 1, complex); h[0] = 1
    for l in lam:
        for m in range(1, M + 1):
            h[m] += l * h[m - 1]
    logf = np.array([lgamma(n) - lgamma(m + n) for m in range(M + 1)])
    co = (1j ** np.arange(M + 1)) * h * np.exp(logf + np.arange(M + 1) * np.log(R))
    mx = np.abs(co).max()
    last = max(i for i in range(M + 1) if abs(co[i]) > 1e-14 * mx)
    rts = np.roots(co[:last + 1][::-1]) * R
    rts = rts[np.abs(rts) < 0.7 * R]
    return np.min(np.abs(rts)) if len(rts) else 0.7 * R


def to_disc(u):
    z = u[0::2] + 1j * u[1::2]
    return z / np.sqrt(1 + np.abs(z) ** 2)


def bessel_zero(nu):
    return float(mp.besseljzero(nu, 1))


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    starts = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    for n in range(2, nmax + 1):
        best = (np.inf, None)
        for s in range(starts):
            u0 = rng.standard_normal(2 * n) * 2
            res = minimize(lambda u: first_zero(to_disc(u)), u0, method="Nelder-Mead",
                           options=dict(maxiter=600 * n, xatol=1e-7, fatol=1e-9))
            if res.fun < best[0]:
                best = (res.fun, to_disc(res.x))
        lam = best[1]
        print("n=%d  min first zero found %.5f   j_{(n-1)/2,1} = %.5f   lam = %s"
              % (n, best[0], bessel_zero((n - 1) / 2), np.round(lam, 3).tolist()), flush=True)
