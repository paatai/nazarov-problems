"""Poincare ratio R_p(f) = E|grad f|^p / (E|f|^p - |E f|^p) on block-symmetric functions of the cube.

A block structure (n_1,...,n_b) means f depends on x in {-1,1}^{n_1+...+n_b} only through the numbers
k_i = #{-1 coordinates in block i}.  Blocks of size 1 are ordinary cube coordinates, so (1,)*n is the full
cube {-1,1}^n and (n,) is the class of symmetric functions.  For such f (gradient as in INV:
d_j f(x) = (f(x) - f(S_j x))/2):
    |grad f|^2(k) = sum_i (n_i - k_i) ((f(k) - f(k+e_i))/2)^2 + k_i ((f(k) - f(k-e_i))/2)^2,
and E is the product of Binomial(n_i, 1/2) laws.  This is exact (no approximation).
"""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom


class Blocks:
    def __init__(self, sizes):
        self.sizes = tuple(int(s) for s in sizes)
        self.shape = tuple(s + 1 for s in self.sizes)
        w = np.ones(self.shape)
        for i, s in enumerate(self.sizes):
            wi = binom.pmf(np.arange(s + 1), s, 0.5)
            sh = [1] * len(self.sizes); sh[i] = s + 1
            w = w * wi.reshape(sh)
        self.w = w
        # multiplicities for the up-difference arrays U_i (k_i = 0..n_i-1)
        self.up = []
        self.dn = []
        for i, s in enumerate(self.sizes):
            k = np.arange(s)
            sh = [1] * len(self.sizes); sh[i] = s
            self.up.append((s - k).reshape(sh).astype(float))   # weight at k   : (n_i - k_i)
            self.dn.append((k + 1).reshape(sh).astype(float))   # weight at k+e : (k_i + 1)

    def _U(self, f, i):
        a = np.take(f, np.arange(self.sizes[i]), axis=i)
        b = np.take(f, np.arange(1, self.sizes[i] + 1), axis=i)
        return (a - b) / 2

    def grad2(self, f):
        g2 = np.zeros(self.shape)
        for i, s in enumerate(self.sizes):
            U2 = self._U(f, i) ** 2
            pad_end = [(0, 0)] * len(self.sizes); pad_end[i] = (0, 1)
            pad_st = [(0, 0)] * len(self.sizes); pad_st[i] = (1, 0)
            g2 += np.pad(self.up[i] * U2, pad_end) + np.pad(self.dn[i] * U2, pad_st)
        return g2

    def value_grad(self, f, p, want_grad=True):
        f = f.reshape(self.shape)
        w = self.w
        g2 = self.grad2(f)
        N = np.sum(w * g2 ** (p / 2))
        af = np.abs(f)
        m = np.sum(w * f)
        D = np.sum(w * af ** p) - abs(m) ** p
        R = N / D
        if not want_grad:
            return R, N, D
        with np.errstate(divide='ignore', invalid='ignore'):
            W = np.where(g2 > 0, w * (p / 2) * g2 ** (p / 2 - 1), 0.0)
        dN = np.zeros(self.shape)
        for i, s in enumerate(self.sizes):
            U = self._U(f, i)
            Wk = np.take(W, np.arange(s), axis=i)
            Wk1 = np.take(W, np.arange(1, s + 1), axis=i)
            V = 2 * U * (self.up[i] * Wk + self.dn[i] * Wk1)
            pad_end = [(0, 0)] * len(self.sizes); pad_end[i] = (0, 1)
            pad_st = [(0, 0)] * len(self.sizes); pad_st[i] = (1, 0)
            dN += np.pad(V / 2, pad_end) - np.pad(V / 2, pad_st)
        dD = w * p * af ** (p - 1) * np.sign(f) - p * abs(m) ** (p - 1) * np.sign(m) * w
        dR = (dN - R * dD) / D
        return R, dR.ravel()


def optimize(B, p, f0, maxiter=5000, gtol=1e-12):
    def fun(x):
        R, g = B.value_grad(x, p)
        # scale invariance: keep ||f|| ~ 1 with a soft penalty that does not change the minimum value
        nr = np.dot(x, x)
        return R + 1e-3 * (nr - 1) ** 2, g + 4e-3 * (nr - 1) * x
    res = minimize(fun, f0.ravel() / np.linalg.norm(f0), jac=True, method='L-BFGS-B',
                   options={'maxiter': maxiter, 'gtol': gtol, 'ftol': 1e-15, 'maxcor': 30})
    x = res.x
    R = B.value_grad(x, p, want_grad=False)[0]
    return R, x.reshape(B.shape)


if __name__ == '__main__':
    # sanity checks: dictator ratio 1, linear function ratio 1/E|f|^p, finite-difference gradient
    B = Blocks((1, 1, 1))
    f = np.zeros(B.shape); f[0, :, :] = 1; f[1, :, :] = -1   # x_1 (k_1 = 0 <-> x_1 = +1)
    for p in (1.2, 1.5, 1.9):
        print('dictator', p, B.value_grad(f, p, False))
    rng = np.random.default_rng(0)
    B = Blocks((1, 3, 2))
    x = rng.standard_normal(np.prod(B.shape))
    p = 1.37
    R, g = B.value_grad(x, p)
    e = 1e-6
    num = np.array([(B.value_grad(x + e * np.eye(len(x))[j], p, False)[0] - B.value_grad(x - e * np.eye(len(x))[j], p, False)[0]) / (2 * e) for j in range(len(x))])
    print('grad check max err', np.max(np.abs(num - g)))
    # symmetric block vs full cube consistency: f = phi(sum) on 4 coordinates
    phi = rng.standard_normal(5)
    Bs = Blocks((4,)); Bf = Blocks((1, 1, 1, 1))
    ff = np.zeros(Bf.shape)
    for idx in np.ndindex(*Bf.shape):
        ff[idx] = phi[sum(idx)]
    print('sym vs full', Bs.value_grad(phi, p, False)[0], Bf.value_grad(ff, p, False)[0])
