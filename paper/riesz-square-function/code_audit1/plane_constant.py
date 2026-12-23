"""A joint test of the identity, of its truncated form and of the multipliers, on a singular measure (evidence, not a proof).

Let P be an n-plane through 0 in R^d, s = n = 2, nu = H^2|_P. The number
    c = int int_{|y|>1, |z|>1, |y-z|<=1} [B_0(y,z) - 2(s-1) K(y).K(z)] dy dz      (right side of (5.3) per unit area, delta = 1)
is a two-point integral in the plane; it does not see the dimension d. By (5.3), (5.5) and the antisymmetry of K on P it is equal to
    sum_{l even} sum_m | int_{S^1} Y_lm |^2  int b_l(tau) / tau^2 dtau ,
where b_l is the multiplier (1.3) for R^d and Y_lm are spherical harmonics on S^{d-1}. So the sum must not depend on d.
c > 0 also shows that the error in Proposition 5.1 does not tend to 0 for surface measures (sentence before Proposition 6.5).
"""
import numpy as np
from scipy.special import gamma, eval_gegenbauer, zeta
from multipliers import b_norm, c0, panels

S = 2.0


def Bfun(p, zx, zy, r, s=S):
    q = np.hypot(zx, zy)
    dot1 = p * (p - zx) / (p ** (s + 1) * r ** (s + 1))
    dot2 = (zx * (zx - p) + zy * zy) / (q ** (s + 1) * r ** (s + 1))
    kk = p * zx / (p ** (s + 1) * q ** (s + 1))
    return ((r ** (1 - s) - q ** (1 - s)) / p ** (s + 1) + (r ** (1 - s) - p ** (1 - s)) / q ** (s + 1)
            + (s - 1) * (dot1 + dot2) - 2 * (s - 1) * kk)


def inner(p):
    """int over z in the disc |z-y|<=1, |z|>1, y=(p,0); polar coordinates about y; |z|=1 is met exactly"""
    ed = np.concatenate([[0.0], 2.0 ** np.arange(-12, 1)])
    if 0 < p - 1 < 1:
        ed = np.unique(np.concatenate([ed, [p - 1], (p - 1) + (1 - (p - 1)) * 2.0 ** -np.arange(1, 20)]))
    rs, wr = panels(ed)
    tot = 0.0
    x, w = np.polynomial.legendre.leggauss(80)
    for r, w1 in zip(rs, wr):
        c = (1 - p * p - r * r) / (2 * p * r)
        thmax = np.pi if c <= -1 else np.arccos(c)
        th = 0.5 * thmax * (x + 1)
        zx, zy = p + r * np.cos(th), r * np.sin(th)
        tot += w1 * r * 2 * 0.5 * thmax * np.sum(w * Bfun(p, zx, zy, r))
    return tot


def direct():
    v = 0.0
    ps, wp = panels(np.concatenate([1 + np.concatenate([[0], 2.0 ** np.arange(-10, 1)]), [3, 5, 9, 17, 33, 65, 129, 257]]))
    v += np.sum(wp * np.array([2 * np.pi * p * inner(p) for p in ps]))
    # tail: 2 pi p * inner(p) ~ const / p^2
    p = 257.0
    return v + 2 * np.pi * p * inner(p) * p


def series(d, s=S, lmax=400):
    lam = (d - 2) / 2
    area = 2 * np.pi ** (d / 2) / gamma(d / 2)
    tt, wt = panels(np.concatenate([[0], 2.0 ** np.arange(-6, 16)]))
    terms = []
    for l in range(0, lmax + 1, 2):
        th, w = panels(np.linspace(0, np.pi / 2, 3 + l // 8))
        ang = 2 * np.pi * 4 * np.sum(w * eval_gegenbauer(l, lam, np.cos(th))) * (2 * l + d - 2) / (d - 2) / area
        I = 2 * np.sum(wt * c0(s, d) / np.pi * b_norm(l, tt, s, d) / tt ** 2)
        terms.append(ang * I)
    terms = np.array(terms)
    return terms


if __name__ == "__main__":
    print(f"direct two-point integral in the plane: {direct():.6f}", flush=True)
    for d in (3, 4, 5, 7, 11):
        t = series(d)
        n = len(t)
        # the terms behave like const/l^3 (d=3) ... ; fit the power from the last terms for the tail
        a = -np.log(t[-1] / t[n // 2]) / np.log((n - 1) / (n // 2))
        tail = t[-1] * (n - 1) ** a * zeta(a, n)
        print(f"d={d}: sum over even l<=400: {t.sum():.6f}, tail (power {a:.2f}) {tail:.6f}, total {t.sum()+tail:.6f}; first terms {np.round(t[:4],5)}", flush=True)
