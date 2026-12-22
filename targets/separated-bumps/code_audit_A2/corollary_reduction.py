# Curated by Paata Ivanisvili
# Corollary A': int_{t0}^oo (tau/B)^{p-1} dtau <= (p-1) int_{b(t0)}^oo Bbar(2s) s^{-p-1} ds, for Young functions B (also irregular ones).
import numpy as np
def check(name, B, p, T=60, n=6001):
    tau = 2.0 ** np.linspace(0, T, n); Bv = B(tau); b = Bv / tau
    assert np.all(np.diff(b) >= -1e-9 * b[1:])
    left = np.trapezoid(b ** (-(p - 1)), tau)
    s = np.exp(np.linspace(np.log(b[0]), np.log(b[-1]) + 1, 6001))
    Bbar = np.array([np.max(2 * x * tau - Bv) for x in s])          # lower bound of Bbar(2s): sup over the grid
    right = (p - 1) * np.trapezoid(Bbar * s ** (-p - 1), s)
    print("%-26s p=%.1f  left %.4f <= right %.4f : %s" % (name, p, left, right, left <= right * (1 + 1e-3)))
for p in (1.5, 2.0, 3.0):
    q = p / (p - 1)
    check("tau^q log^(q-1+0.5)", lambda x: x ** q * np.log(np.e + x) ** (q - 1 + 0.5), p)
    def irr(x):                                                    # piecewise linear, slopes jump on a sparse sequence
        k = np.array([0, 3, 8, 16, 30, 60]); kn = 2.0 ** k; sl = kn[1:] ** (q - 1) * (1 + k[1:]) ** 2.0
        v = np.zeros_like(x)
        for a, c, m in zip(kn[:-1], kn[1:], sl): v += m * np.clip(x - a, 0, c - a)
        return v + x
    check("piecewise linear", irr, p)
