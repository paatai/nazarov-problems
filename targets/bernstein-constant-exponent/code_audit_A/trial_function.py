# Curated by Paata Ivanisvili
"""EVIDENCE ONLY (double precision).  Theorem 1, Section 3: the explicit functions, computed from their definitions.
(a) the interpolant F of 3.2 from its series (alternating tail by repeated averaging) against (3.4);
(b) max and min of D = x^p - F on (0,1] and sup |D| on [1,200], compared with e_0 and 46 p^2 l^2;
(c) the residue functional of (1 - z^2/a^2) sin z, a^2 = 2p: its value on |x|^p from the series against -c_p J, its value on F (must be 0), and (3.3)."""
import sys
import numpy as np

g, wg = np.polynomial.legendre.leggauss(20)
ed = np.linspace(-46, 46, 185)
s = np.concatenate([(b + a) / 2 + (b - a) / 2 * g for a, b in zip(ed[:-1], ed[1:])])
ws = np.concatenate([(b - a) / 2 * wg for a, b in zip(ed[:-1], ed[1:])])
t = np.exp(s)
one = np.where(t < 0.05, t ** 2 / 6 - 7 * t ** 4 / 360 + 31 * t ** 6 / 15120, 1 - t / np.sinh(np.minimum(t, 700)))      # 1 - t/sinh t

def alt(f, K=4000, m=14):
    """sum_{k>=1} (-1)^k f(k)"""
    k = np.arange(1, K + m + 1)
    S = np.cumsum((-1.0) ** k * f(k))[-(m + 1):]
    while len(S) > 1:
        S = (S[1:] + S[:-1]) / 2
    return S[0]

for a_ in sys.argv[1:]:
    p = float(a_); l = (1 - np.log(2 * p)) / 2; e0 = 0.5 - p * l / 2; b = 2 * e0; cp = 2 / np.pi * np.sin(np.pi * p / 2)
    r = lambda x: np.array([np.sum(ws * np.exp(p * s) * one / (y * y + t * t)) for y in np.atleast_1d(x)])
    D = lambda x: e0 * np.cos(x) + (x ** p - b) * np.sin(x) / x - cp * r(x) * x * np.sin(x)
    F = lambda x: b * np.sin(x) / x - e0 * np.cos(x) + 2 * x * np.sin(x) * alt(lambda k: (np.pi * k) ** p / (x * x - (np.pi * k) ** 2))
    err = max(abs(x ** p - F(x) - D(x)[0]) for x in (0.01, 0.05, 0.7, 2.0, 5.0, 17.0, 40.3))
    a = np.sqrt(2 * p)
    x1 = np.unique(np.concatenate([np.logspace(-14, 0, 800), np.linspace(a / 3, min(3 * a, 1), 400)])); x2 = np.linspace(1, 200, 12000)
    D1, D2 = D(x1), D(x2)
    N = 2 + a * np.tan(a / 2)
    om = lambda k: (np.pi * k) ** p / ((np.pi * k) ** 2 / a ** 2 - 1)
    LX = -a ** (p + 1) / np.sin(a) - 2 * alt(om)                                          # Lambda(|x|^p)
    LF = e0 - (a ** p - D(a)[0]) * a / np.sin(a) - 2 * alt(om) + e0 * (1 - a / np.tan(a))   # Lambda(F), F(0) = e0, F(pi k) = (pi k)^p - (-1)^k e0
    cJ = a ** p - cp * a * a * r(a)[0]
    print(f"p={a_}: (a) |series-(3.4)| <= {err:.1e}; (b) max_(0,1] D - e0 = {D1.max() - e0:.4e}, min_(0,1] (D + e0) = {(D1 + e0).min():.2e} > 0, sup_[1,200]|D| - e0 = {np.abs(D2).max() - e0:.4e}, "
          f"46p^2l^2 = {46 * (p * l) ** 2:.2e}; (c) Lambda(|x|^p)+c_pJ = {LX + cJ:.1e}, Lambda(F) = {LF:.1e}, (3.3) = {cJ / N:.12f}, e0 = {e0:.12f}, sup|D| = {max(np.abs(D1).max(), np.abs(D2).max(), e0):.12f}", flush=True)
