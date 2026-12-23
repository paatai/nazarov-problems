"""Zonal test bench for the operator T_k on even functions on S^{n-1}.

Curated by Paata Ivanisvili.  Evidence only, never proof.

h(t) = sum_{j even} a_j G_j(t), G_j = Gegenbauer polynomial normalised by G_j(1)=1,
T_k h = sum_j t_j(k) a_j G_j,
t_j(k) = (-1)^{j/2} prod_{i<j/2} (2i+k)/(2i+n-k).
If h = c rho_K^{n-k} and T_k h = c' rho_L^k > 0 then L = I_k K up to a dilation and
(|I_k K|/|I_k B_K|)^{k/n} = ||T_k h||_{n/k} / ||h||_{n/(n-k)}   (norms w.r.t. probability measure).
"""
import numpy as np
from scipy.special import roots_jacobi, eval_gegenbauer


class Zonal:
    def __init__(self, n, k, J=60, M=400):
        self.n, self.k, self.J = n, k, J
        al = (n - 3) / 2.0
        x, w = roots_jacobi(M, al, al)
        self.x, self.w = x, w / w.sum()
        lam = n / 2.0 - 1.0
        self.js = np.arange(0, J + 1, 2)
        G = []
        for j in self.js:
            if lam == 0:
                g = np.cos(j * np.arccos(x))
            else:
                g = eval_gegenbauer(j, lam, x) / eval_gegenbauer(j, lam, 1.0)
            G.append(g)
        self.G = np.array(G)
        self.norm2 = (self.G ** 2) @ self.w
        self.t = self.mult(k)

    def mult(self, k):
        n = self.n
        out = [1.0]
        for i in range(len(self.js) - 1):
            out.append(-out[-1] * (2 * i + k) / (2 * i + n - k))
        return np.array(out)

    def coeffs(self, h):
        return (self.G * self.w) @ h / self.norm2

    def apply(self, h, k=None):
        t = self.t if k is None else self.mult(k)
        return (t * self.coeffs(h)) @ self.G

    def lp(self, f, p):
        return (self.w @ np.abs(f) ** p) ** (1.0 / p)

    def ratio(self, h):
        n, k = self.n, self.k
        g = self.apply(h)
        return self.lp(g, n / k) / self.lp(h, n / (n - k)), g.min(), h.min()
