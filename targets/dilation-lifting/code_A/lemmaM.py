"""Numerical test of Lemma M (gamma-mixture route for kappa = -1/m < 0, n = 1).

For V > 0 convex on K = (lo, hi), mu ~ V^{-(m+1)}, nu_s ~ exp(-s V), pi(ds) ~ s^m Z(s) ds:
  LHS(b) = int G_s(b)^delta pi(ds),  G(b) = mu((b, hi)),  RHS(b) = (delta G^{-1/m} + 1 - delta)^{-m}.
Lemma M claims LHS >= RHS.  Evidence only.
"""
import numpy as np
from scipy import integrate
from scipy.special import gammaln
import sys


def make_case(name):
    if name == "model":            # V = 1 + x/m on (0, inf): equality expected
        return (lambda x, m: 1 + x / m), 0.0, np.inf
    if name == "trunc_model":      # V = 1 + x/m on (0, L)
        return (lambda x, m: 1 + x / m), 0.0, 3.0
    if name == "quad":             # V = 1 + x^2 on R
        return (lambda x, m: 1 + x * x), -np.inf, np.inf
    if name == "cosh":
        return (lambda x, m: np.cosh(x)), -np.inf, np.inf
    if name == "abs":              # two-sided model
        return (lambda x, m: 1 + np.abs(x)), -np.inf, np.inf
    if name == "model_plus_quad":  # V = 1 + x/m + x^2 on (0, inf)
        return (lambda x, m: 1 + x / m + x * x), 0.0, np.inf
    if name == "decr":             # V = 1 + (3 - x) on (0, 3): density increasing
        return (lambda x, m: 1 + (3.0 - x)), 0.0, 3.0
    if name == "kink":             # V = 1 + max(0, x - 1) * 5 on (0, inf)
        return (lambda x, m: 1 + 5 * np.maximum(0.0, x - 1.0)), 0.0, np.inf
    raise ValueError(name)


def xint(f, lo, hi):
    pts = None
    if np.isfinite(lo) and np.isfinite(hi):
        return integrate.quad(f, lo, hi, limit=400, epsabs=0, epsrel=1e-11)[0]
    if np.isfinite(lo):
        return integrate.quad(f, lo, np.inf, limit=400, epsabs=0, epsrel=1e-11)[0]
    if np.isfinite(hi):
        return integrate.quad(f, -np.inf, hi, limit=400, epsabs=0, epsrel=1e-11)[0]
    return (integrate.quad(f, -np.inf, 0, limit=400, epsabs=0, epsrel=1e-11)[0]
            + integrate.quad(f, 0, np.inf, limit=400, epsabs=0, epsrel=1e-11)[0])


def test(name, m, b, delta):
    V, lo, hi = make_case(name)
    Vmin = 1.0  # all test V are >= 1 here (cosh >= 1)
    Zmu = xint(lambda x: V(x, m) ** (-(m + 1)), lo, hi)
    Gb = xint(lambda x: V(x, m) ** (-(m + 1)), b, hi) / Zmu
    lg = gammaln(m + 1)

    def integrand(u, power):
        s = np.exp(u)
        # scale out exp(-s*Vmin) for stability
        Z = xint(lambda x: np.exp(-s * (V(x, m) - Vmin)), lo, hi)
        T = xint(lambda x: np.exp(-s * (V(x, m) - Vmin)), b, hi)
        if T <= 0 or Z <= 0:
            return 0.0
        logw = m * u + u - s * Vmin - lg - np.log(Zmu)
        return np.exp(logw) * Z ** (1 - power) * T ** power

    lhs = integrate.quad(lambda u: integrand(u, delta), -40, 6, limit=300, epsrel=1e-9)[0]
    chk = integrate.quad(lambda u: integrand(u, 1.0), -40, 6, limit=300, epsrel=1e-9)[0]
    rhs = (delta * Gb ** (-1.0 / m) + 1 - delta) ** (-m)
    return Gb, chk, lhs, rhs


if __name__ == "__main__":
    cases = sys.argv[1:] or ["model", "trunc_model", "quad", "abs", "model_plus_quad", "decr", "kink", "cosh"]
    for name in cases:
        V, lo, hi = make_case(name)
        for m in [0.5, 1.0, 3.0]:
            for delta in [0.2, 0.5, 0.9]:
                bs = {"model": [0.3, 2.0], "trunc_model": [0.3, 1.5, 2.7], "quad": [-1.0, 0.0, 1.0],
                      "abs": [-1.0, 0.5, 2.0], "model_plus_quad": [0.2, 1.0], "decr": [0.5, 2.0, 2.9],
                      "kink": [0.5, 1.2, 2.0], "cosh": [-1.0, 0.0, 1.5]}[name]
                for b in bs:
                    Gb, chk, lhs, rhs = test(name, m, b, delta)
                    flag = "OK " if lhs >= rhs - 1e-9 else "FAIL"
                    print(f"{flag} {name:16s} m={m:4.1f} d={delta:.1f} b={b:5.2f} G={Gb:.6f} (chk {chk:.6f}) "
                          f"LHS={lhs:.8f} RHS={rhs:.8f} diff={lhs - rhs:+.2e}", flush=True)
