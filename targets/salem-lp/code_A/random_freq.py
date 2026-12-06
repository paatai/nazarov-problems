"""Evidence for constructor_A Theorem 5 (polynomially short arcs).

Limit (N -> infinity) L^p density of f_N = prod_s P_s(x, N^s x) is M^S * Pi(x - x_*),  Pi(u) = prod_s G(L_s u),
G(t) = h_p(sin(t/2)) / h_p(0)  (p < 2, x_* = pi).  L_s i.i.d. uniform in (L, 2L].
We report the fraction of int_T Pi carried by |u| <= A/L, and the empirical mean of G(n u) over n in (L, 2L].
"""
import numpy as np

rng = np.random.default_rng(12345)
w = np.linspace(0, 2 * np.pi, 4001)[:-1]
cw = np.cos(w)


def h(p, c):
    c = np.atleast_1d(c)
    return np.array([np.mean((1 + 4 * cw ** 2 + 4 * ci * cw) ** (p / 2)) for ci in c])


p = 1.0
cgrid = np.linspace(0, 1, 2001)
hgrid = h(p, cgrid)
M = hgrid[0]


def G(t):
    s = np.abs(np.sin(np.asarray(t) / 2))
    return np.interp(s, cgrid, hgrid) / M


tt = np.linspace(-np.pi, np.pi, 200001)
print(f"p={p}: mean of G over T = {G(tt).mean():.5f}; max of G on ||t||>=1/2: {G(tt[np.abs(tt) >= 0.5]).max():.5f}")

for L, A in [(50, 3), (200, 3), (800, 3)]:
    u = np.linspace(-np.pi, np.pi, 60 * L + 1)[:-1]  # ~30 grid points per period 2*pi/(2L) of the fastest factor
    for S in [10, 40, 160, 640]:
        fr = []
        for trial in range(5):
            Ls = rng.integers(L + 1, 2 * L + 1, size=S)
            logPi = np.zeros_like(u)
            for Lsv in Ls:
                logPi += np.log(G(Lsv * u))
            Pi = np.exp(logPi - logPi.max())
            fr.append(Pi[np.abs(u) <= A / L].sum() / Pi.sum())
        print(f"L={L} S={S} (m=3^{S}) arc |u|<={A}/L (length {2*A/L:.4f}, uniform share {A/(L*np.pi):.4f}): "
              f"mass fraction over 5 random draws = " + " ".join(f"{x:.3f}" for x in fr))
