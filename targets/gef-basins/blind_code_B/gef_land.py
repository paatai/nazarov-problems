"""GEF sample landscape (numerics only). f(z) = sum_{k<=K} xi_k z^k / sqrt(k!)."""
import numpy as np
from math import lgamma


class GEFLand:
    def __init__(self, seed, K=150, zero_box=7.5, coeffs=None):
        if coeffs is None:
            rng = np.random.default_rng(seed)
            xi = (rng.standard_normal(K + 1) + 1j * rng.standard_normal(K + 1)) / np.sqrt(2)
            c = xi * np.exp(-0.5 * np.array([lgamma(k + 1) for k in range(K + 1)]))
        else:
            c = np.asarray(coeffs, dtype=complex)
            K = len(c) - 1
        self.c = c
        self.K = K
        self.Z = self.find_zeros(zero_box)

    def fd(self, w):
        """f, f', f'' via Horner."""
        w = np.asarray(w, dtype=complex)
        f = np.zeros_like(w)
        f1 = np.zeros_like(w)
        f2 = np.zeros_like(w)
        for k in range(self.K, -1, -1):
            f2 = f2 * w + 2 * f1
            f1 = f1 * w + f
            f = f * w + self.c[k]
        return f, f1, f2

    def phi(self, w):
        f, f1, _ = self.fd(w)
        return f1 / f

    def psi(self, w):
        f, f1, f2 = self.fd(w)
        return f2 / f - (f1 / f) ** 2

    def U(self, w):
        f, _, _ = self.fd(w)
        return np.log(np.abs(f)) - np.abs(np.asarray(w)) ** 2 / 2

    def V(self, w):
        w = np.asarray(w, dtype=complex)
        return w - np.conj(self.phi(w))

    def find_zeros(self, R, h=0.25):
        xs = np.arange(-R, R + 1e-9, h)
        X, Y = np.meshgrid(xs, xs)
        W = (X + 1j * Y).ravel()
        for _ in range(60):
            f, f1, _ = self.fd(W)
            st = -f / f1
            a = np.abs(st)
            st = np.where(a > 0.2, 0.2 * st / np.maximum(a, 1e-300), st)
            W = W + st
        f, f1, _ = self.fd(W)
        ok = (np.abs(f / f1) < 1e-10) & (np.abs(W.real) < R + 0.5) & (np.abs(W.imag) < R + 0.5)
        W = W[ok]
        out = []
        for w in W:
            if all(abs(w - u) > 1e-6 for u in out):
                out.append(w)
        return np.array(out)
