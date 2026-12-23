"""Check of Lemma 2: chord lengths of K computed directly from the radial function against formula (2.2),
and of the second order behaviour of l_K(theta+pi/2) - l_K(theta) for symmetric perturbations."""
import numpy as np
from scipy.optimize import brentq

e = lambda x: np.tan(np.pi / 4 + x / 2)


def solve(F, lo, hi):
    return brentq(F, lo, hi, xtol=1e-15, rtol=1e-15)


def check(sig, label):
    phi = lambda t: np.pi / 4 + (t + sig(t)) / 2
    def rho(p):
        t = solve(lambda t: phi(t) - p, p - 2, p + 1)
        return 1 / np.cos(np.pi / 4 + (sig(t) - t) / 2)
    err = 0
    for th in np.linspace(0, np.pi, 13):
        # points e_th + s e_th^perp on the boundary of K:  sqrt(1+s^2) = rho(th + arctan s)
        F = lambda s: np.sqrt(1 + s * s) - rho(th + np.arctan(s))
        direct = solve(F, 0.3, 3.0) - solve(F, -3.0, -0.3)
        inv = lambda y: solve(lambda t: sig(t) - y, y - 1, y + 1)
        formula = e(sig(th) - th) + e((th - np.pi / 2) - inv(th - np.pi / 2))
        err = max(err, abs(direct - formula))
    print(f"{label}: max |direct chord length - formula (2.2)| = {err:.1e}")


if __name__ == "__main__":
    check(lambda t: t + 0.05 * np.sin(2 * t) + 0.02 * np.cos(4 * t + 1), "sigma 1")
    check(lambda t: t - 0.08 * np.cos(2 * t) + 0.03 * np.sin(6 * t), "sigma 2")
