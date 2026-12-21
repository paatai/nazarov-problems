"""Condition (M) of C7 for N = 2 and real k in (0,2): maximise
   || int_0^oo r^{k-1} |chi^(r.)|^2 dr ||_{L^{N/k}(S^1)} / ||chi||_{2N/(2N-k)}^2
over sums of 2 or 3 bubbles a_i ((w-c_i)'A_i(w-c_i)+1)^{-(2N-k)/2}, a_i>0 (their Fourier transforms are explicit).
By affine invariance the first bubble is the standard one.  Value 1 = value at chi = (1+|w|^2)^{-(2N-k)/2}.
A value > 1 would refute (M).  Every maximiser is re-evaluated on a finer grid (the first version of this script produced
false values > 1 from under-resolved, very eccentric bubbles; at k = N/2 = 1 condition (M) is a theorem and serves as control).
Curated by Paata Ivanisvili.  Evidence only."""
import sys
import numpy as np
from scipy.special import gamma, kv
from scipy.optimize import minimize

N = 2


def comp(br, m):
    xg, wg = np.polynomial.legendre.leggauss(m)
    X = np.concatenate([0.5 * (b - a) * xg + 0.5 * (a + b) for a, b in zip(br[:-1], br[1:])])
    W = np.concatenate([0.5 * (b - a) * wg for a, b in zip(br[:-1], br[1:])])
    return X, W


class Grid:
    def __init__(self, nr, mt, nu_, np_, smax=4.0):
        s, ws = comp(np.concatenate([[-40, -20, -10, -6], np.linspace(-4, smax, nr)]), 12)
        self.r, self.ws = np.exp(s), ws
        an = np.pi * np.arange(mt) / mt
        self.XI = self.r[:, None, None] * np.stack([np.cos(an), np.sin(an)], -1)[None]
        ux, uw = np.polynomial.legendre.leggauss(nu_)
        pa = 2 * np.pi * np.arange(np_) / np_
        U, P = np.meshgrid(ux, pa, indexing="ij")
        rad = np.sqrt((1 - U) / (1 + U))
        self.WX = np.stack([rad * np.cos(P), rad * np.sin(P)], -1)
        self.WW = (uw[:, None] / (1 + U) ** 2) * 2 * np.pi / np_

    def ratio(self, par, k):
        al = (2 * N - k) / 2
        nu = al - N / 2
        chi, ch = 0, 0
        for p in np.concatenate([np.zeros(6), par]).reshape(-1, 6):
            a = np.exp(p[0]); c = p[1:3]
            L = np.array([[np.exp(p[3]), 0], [p[4], np.exp(p[5])]])
            A = L @ L.T
            d = self.WX - c
            chi = chi + a * (np.einsum("...i,ij,...j->...", d, A, d) + 1) ** (-al)
            rho = np.sqrt(np.einsum("...i,ij,...j->...", self.XI, np.linalg.inv(A), self.XI))
            ch = ch + a * np.exp(-1j * (self.XI @ c)) / np.sqrt(np.linalg.det(A)) * 2 * np.pi ** (N / 2) / gamma(al) * (rho / 2) ** nu * kv(nu, rho)
        At = (self.ws * self.r ** k) @ np.abs(ch) ** 2
        qn = N / k
        return np.mean(At ** qn) ** (1 / qn) / np.sum(self.WW * chi ** (2 * N / (2 * N - k))) ** ((2 * N - k) / N)


lo_, hi_ = Grid(14, 48, 56, 64), Grid(40, 256, 240, 256, smax=5.0)
rng = np.random.default_rng(2)
for k in (0.7, 1.0, 1.3, 1.5, 1.8):
    b0, b1 = lo_.ratio(np.zeros(0), k), hi_.ratio(np.zeros(0), k)
    vals = []
    for start in range(5):
        m = 1 + start % 2
        box = np.tile([1.5, 2.0, 2.0, 0.9, 0.9, 0.9], m)
        x0 = np.clip(rng.normal(size=6 * m) * 0.7, -0.9, 0.9)
        res = minimize(lambda x: -np.log(lo_.ratio(x, k) / b0), x0, method="L-BFGS-B", bounds=[(-b, b) for b in box], options={"maxiter": 40})
        vals.append((hi_.ratio(x0, k) / b1, lo_.ratio(res.x, k) / b0, hi_.ratio(res.x, k) / b1))
    print("k=%.1f (start, maximised coarse, maximised fine):" % k, " ".join("(%.5f, %.7f, %.7f)" % v for v in vals))
    sys.stdout.flush()
