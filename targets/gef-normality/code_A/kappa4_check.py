"""Evidence only (not proof) for constructor_A.md, Part Z.

M(lam) = pi^3 |lam|^4 sum_{a>=1} a^{-3} exp(-pi^2 |lam|^2 / a)   (NS, Thm 1.1; P064 TeX l. 293-302)

1. Checks c*min(r^4,1) <= M(r) <= min(pi^3 zeta(3) r^4, 1/pi) on a grid, and monotonicity.
2. For phi(x) = exp(-|x|^2/(2L^2)) computes
       kappa4(S_inf) = (3/4) int |(phi^2)^(lam)|^2 (M(lam) - 1/(2 pi)) dlam,
   with (phi^2)^(lam) = pi L^2 exp(-pi^2 L^2 |lam|^2), and Var S_inf = L^2/2.
   Claim checked: kappa4 > 0 for small L, kappa4 < 0 for large L, so a phi with kappa4 != 0 exists
   (the proof only needs L large: kappa4 ~ -(3/(8 pi)) int phi^4 = -(3/16) L^2).
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import zeta


def M(r, amax=200000):
    # sum_{a>=1} a^{-3} exp(-pi^2 r^2 / a); tail a > amax bounded by sum a^{-3} ~ 1/(2 amax^2)
    a = np.arange(1, amax + 1, dtype=float)
    return np.pi**3 * r**4 * np.sum(a**-3 * np.exp(-np.pi**2 * r**2 / a))


def check_M():
    rs = np.concatenate([np.logspace(-3, 0, 40), np.linspace(1.0, 20.0, 40)])
    vals = np.array([M(r) for r in rs])
    upper = np.minimum(np.pi**3 * zeta(3) * rs**4, 1 / np.pi)
    ratio_low = vals / np.minimum(rs**4, 1.0)
    print("max M/upper =", np.max(vals / upper))
    print("min M/min(r^4,1) =", np.min(ratio_low), " (lower constant c)")
    print("monotone increasing:", bool(np.all(np.diff(vals) >= -1e-14)))
    print("M(20) * pi =", M(20.0) * np.pi)


def kappa4(L):
    f = lambda r: (np.pi * L**2) ** 2 * np.exp(-2 * np.pi**2 * L**2 * r**2) * (M(r, 20000) - 1 / (2 * np.pi)) * 2 * np.pi * r
    cut = 12.0 / (np.pi * L)
    val, err = quad(f, 0, cut, limit=400)
    return 0.75 * val


if __name__ == "__main__":
    check_M()
    for L in [0.05, 0.1, 0.2, 0.3, 0.5, 1.0, 2.0, 4.0]:
        k4 = kappa4(L)
        var = L**2 / 2
        print(f"L={L:5.2f}  kappa4={k4:+.6e}  excess kurtosis kappa4/Var^2={k4/var**2:+.4f}  large-L prediction -(3/16)L^2={-(3/16)*L**2:+.4e}")
