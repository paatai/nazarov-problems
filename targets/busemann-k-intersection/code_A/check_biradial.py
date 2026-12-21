# Curated by Paata Ivanisvili
"""Numerical sanity checks (evidence only) for Busemann's inequality for k-intersection bodies.

Functions on S^{n-1} that depend only on |y| and |z|, x = (y,z) in R^m x R^{n-m}, are expanded in the zonal basis
P_j^{(alpha,beta)}(cos 2 phi), alpha = (n-m)/2-1, beta = m/2-1, |z| = sin phi, |y| = cos phi.  These have degree 2j, and the
normalised Fourier operator I_k (I_k 1 = 1) multiplies degree 2j by
    lam_j = (-1)^j Gamma(j+k/2) Gamma((n-k)/2) / (Gamma(k/2) Gamma(j+(n-k)/2)).
We evaluate  Phi(f) = || I_k f ||_{n/k} / || f ||_{n/(n-k)}  (probability measure on the sphere); the claim is Phi <= 1.
Usage: python3 check_biradial.py n k m
"""
import sys
import numpy as np
from scipy.special import roots_jacobi, eval_jacobi, gammaln


class Biradial:
    def __init__(self, n, k, m, J=160, Q=700):
        self.n, self.k, self.m = n, k, m
        al, be = (n - m) / 2 - 1, m / 2 - 1
        x, w = roots_jacobi(Q, al, be)
        self.x, self.w = x, w / w.sum()
        P = np.array([eval_jacobi(j, al, be, x) for j in range(J)])
        nrm = np.sqrt((P ** 2 * self.w).sum(axis=1))
        self.P = P / nrm[:, None]
        j = np.arange(J)
        s = gammaln(j + k / 2) + gammaln((n - k) / 2) - gammaln(k / 2) - gammaln(j + (n - k) / 2)
        self.lam = (-1.0) ** j * np.exp(s)
        self.proj = self.P.T @ (self.P * self.w)             # projection to degree < 2J
        self.T = (self.P.T * self.lam) @ (self.P * self.w)   # matrix of I_k composed with this projection

    def norm(self, f, p):
        return (np.abs(f) ** p * self.w).sum() ** (1 / p)

    def phi(self, f):
        # quotient of the polynomial proj(f): an honest test function even if f itself is not resolved by the basis
        return self.norm(self.T @ f, self.n / self.k) / self.norm(self.proj @ f, self.n / (self.n - self.k))

    def ellipsoid(self, a):
        z2 = (1 - self.x) / 2
        y2 = 1 - z2
        return (y2 + a * z2) ** (-(self.n - self.k) / 2)

    def ascend(self, f, it=400):
        """Power iteration for max ||T f||_{p'} / ||f||_p (T is self-adjoint)."""
        p, q = self.n / (self.n - self.k), self.n / self.k
        for _ in range(it):
            h = self.T @ f
            h = h / np.abs(h).max()
            g = np.sign(h) * np.abs(h) ** (q - 1)
            v = self.T @ g
            v = v / np.abs(v).max()
            f = np.sign(v) * np.abs(v) ** (1 / (p - 1))
            f = f / self.norm(f, p)
        return f


if __name__ == "__main__":
    n, k, m = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    B = Biradial(n, k, m)
    rng = np.random.default_rng(1)
    print("n,k,m =", n, k, m, " n/k =", n / k)
    print("ellipsoids (should be 1):", [round(B.phi(B.ellipsoid(a)), 10) for a in (0.3, 1.0, 2.5)])
    worst, worst_pos = 0, 0
    for t in range(4000):
        c = rng.normal(size=6) / (1 + np.arange(6)) ** rng.uniform(0, 2)
        c = c / np.abs(B.P[:6]).max(axis=1)                  # otherwise f lives near a pole when m = 1
        ex = rng.uniform(0.2, 3) * (c @ B.P[:6])
        f = np.exp(np.clip(ex - ex.max(), -40, 0))
        h = B.T @ f
        r = B.phi(f)
        worst = max(worst, r)
        if h.min() >= 0:
            worst_pos = max(worst_pos, r)
    print("random positive f: max Phi = %.6f ; among those with I_k f >= 0: %.6f" % (worst, worst_pos))
    res = []
    for t in range(12):
        c = rng.normal(size=8)
        f = c @ B.P[:8]
        if t % 2 == 0:
            f = np.exp(np.clip(f - f.max(), -40, 0))
        f = B.ascend(f)
        res.append(B.phi(f))
    print("ascent from random data: final Phi =", np.round(res, 6))
