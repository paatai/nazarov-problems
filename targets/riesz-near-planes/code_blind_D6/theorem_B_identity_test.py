# Curated by Paata Ivanisvili
# Numerical test of the identity behind Theorem B (blind reading of n045 part D6):
# nu homogeneous of degree s, d nu = r^(s-1) dr d sigma(omega), int omega d sigma = 0, then for x off supp nu
#   x . R nu(x) = c(s) int_0^oo tau^(-1/2) ( Theta(0,1) - Theta(x,tau) ) d tau,   c(s) = 2^(-(s+1)/2)/Gamma((s+1)/2).
# Here sigma = sum a_j delta_{omega_j} (rays); growth is not needed for a point x off the rays.
import numpy as np
from math import gamma, pi
from scipy.integrate import quad


def test(s, om, a, x):
    c = 2 ** (-(s + 1) / 2) / gamma((s + 1) / 2)

    # left side, r = e^L, principal value at infinity: sum over j is taken first
    def lhs_int(L):
        r = np.exp(L)
        w = x - r * om
        return np.sum(a * (w @ x) * np.sum(w * w, axis=1) ** (-(s + 1) / 2)) * r ** s

    lhs = sum(quad(lhs_int, lo, lo + 1, epsabs=1e-13, epsrel=1e-12, limit=200)[0] for lo in range(-40, 16))

    def defect(tau):
        z = x / np.sqrt(tau)

        # int_0^oo (exp(-r^2/2) - exp(-|r om - z|^2/2)) r^(s-1) dr with r = q^(1/s)
        def g(r):
            return np.sum(a * (np.exp(-r * r / 2) - np.exp(-np.sum((r * om - z) ** 2, axis=1) / 2))) * r ** (s - 1)

        R = np.linalg.norm(z) + 12
        knots = [0, 1e-3, 1e-2, 0.1, 0.5, 1, 2, 4, 8] + list(np.arange(12, R, 4)) + [R]
        knots = sorted(k for k in set(knots) if k <= R)
        return sum(quad(g, lo, hi, epsabs=1e-12, epsrel=1e-10, limit=200)[0] for lo, hi in zip(knots[:-1], knots[1:]))

    def rhs_int(L):
        tau = np.exp(L)
        return np.sqrt(tau) * defect(tau)

    lo, hi = -11.0, 22.0
    rhs = sum(quad(rhs_int, l, l + 3, epsabs=1e-9, epsrel=1e-8, limit=60)[0] for l in np.arange(lo, hi, 3))
    # tails: for tau -> 0 defect = Theta(0,1) (up to exponentially small terms for x off the rays)
    Z = np.sum(a) * 2 ** (s / 2 - 1) * gamma(s / 2)
    rhs += 2 * np.exp(lo / 2) * Z
    # for tau -> oo defect ~ q/tau, q from the last point
    T = np.exp(lo + 3 * len(np.arange(lo, hi, 3)))
    rhs += 2 * defect(T) * np.sqrt(T)
    return lhs, c * rhs


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    for s in (0.7, 1.5, 2.3):
        for d in (2, 3):
            m = d + 2
            om = rng.normal(size=(m, d))
            om /= np.linalg.norm(om, axis=1)[:, None]
            a = rng.uniform(0.5, 1.5, size=m)
            # close the polygon: add one more ray so that sum a_j om_j = 0
            v = -(a @ om)
            om = np.vstack([om, v / np.linalg.norm(v)])
            a = np.append(a, np.linalg.norm(v))
            x = rng.normal(size=d)
            L, R = test(s, om, a, x)
            print(f"s={s} d={d}  x.R nu(x)={L:.8f}   c int tau^-1/2 (Z-Theta) = {R:.8f}   diff={abs(L-R):.1e}")
