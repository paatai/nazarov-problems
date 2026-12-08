"""Evidence for the missing lemma ML (constructor_A §6.3): cross-Gram Schur norm between the Geronimus ONBs of two
AP blocks with the same step delta, block sizes n, separated by D (frequency of the second block shifted by D):
    X_{kl} = int e^{iDx} conj(phi_k(z(x))) phi_l(z(x)) W(x) dx,   eta = max(max row sum, max col sum) of |X|.
If eta <= 1/2, the gluing principle (Prop. 6.1) gives a bounded ONB of the union with the common weight W_delta.
Reports the smallest D (on a geometric grid) with eta <= 1/2, and fits D*(n) ~ n^p.
"""
import numpy as np
import importlib.util, sys


def phis(z, a, n):
    rho = np.sqrt(1 - a * a)
    p, ps = np.ones_like(z), np.ones_like(z)
    out = [p]
    for _ in range(n - 1):
        p, ps = (z * p + a * ps) / rho, (ps + a * z * p) / rho
        out.append(p)
    return np.array(out)


def cross_eta(delta, n, D, m=None):
    beta = 1.5 * delta
    a = np.cos(beta / 2)
    if m is None:
        m = int(150 + 2.5 * (1.5 * D + 2 * n))
    g, gw = np.polynomial.legendre.leggauss(m)
    ph = (g + 1) * np.pi / 2
    dph = gw * np.pi / 2
    th = np.pi + beta * np.cos(ph)               # theta in the arc
    x = 0.5 + (th - np.pi) / delta               # x in [-1, 2]
    s = np.sin(th / 2)
    w = np.sqrt(np.maximum(s**2 - a**2, 0)) / ((1 - a) * s)
    dmu = w * beta * np.sin(ph) * dph / (2 * np.pi)
    P = phis(np.exp(1j * th), a, n)              # n x m
    X = (P.conj() * (np.exp(1j * D * x) * dmu)) @ P.T
    A = np.abs(X)
    return max(A.sum(axis=0).max(), A.sum(axis=1).max())


if __name__ == "__main__":
    for delta in [0.05, 0.5, 1.5]:
        res = []
        for n in [4, 8, 16, 32, 64]:
            Ds = n * 2.0 ** np.arange(-2, 9.01, 0.25)
            Dstar = None
            for D in Ds:
                if cross_eta(delta, n, D) <= 0.5:
                    # require it to stay below 1/2 for the next few grid points
                    if all(cross_eta(delta, n, D * f) <= 0.5 for f in [1.19, 1.41, 2.0]):
                        Dstar = D
                        break
            res.append((n, Dstar))
            print(f"delta={delta} n={n:3d}: smallest D with eta<=1/2 (stable) ~ {Dstar}", flush=True)
        ns = np.array([r[0] for r in res if r[1]], float)
        ds = np.array([r[1] for r in res if r[1]], float)
        if len(ns) >= 2:
            p = np.polyfit(np.log(ns[1:]), np.log(ds[1:]), 1)[0]
            print(f"delta={delta}: fitted exponent D* ~ n^{p:.2f}", flush=True)
