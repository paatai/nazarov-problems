"""Numerical tools for Section 9 (evidence only).

* BNPWeird: the 2x2 weird function U = conj(z) Q^{-1} A of Baratchart-Nazarov-Peller (Theorem 2.5 of the paper),
  for B = [[alpha, beta], [conj(beta), 1 - alpha]], alpha = 1/2 + a cos(2 theta), beta = b z.  The factorizations
  B = Psi^* Psi and A^2 = Q Q^* (A = Psi Psi^*) are computed by Bauer's method (Cholesky factor of a block Toeplitz
  matrix), which converges geometrically here because B is a trigonometric polynomial with eigenvalues in [c, 1].
* hankel_norm_ascent(X, q, K, starts): a LOWER bound for ||H_X : H^q(C^2) -> H^2_-(C^2)||, by L-BFGS ascent of
  ||P_-(X f)||_2 / ||f||_q over vector polynomials f of degree < K (multi-start).
* dist_dual(X, p, K, starts): a LOWER bound for dist_{L^p}(X, H^p(M_2)) (operator norm), by ascent of
  |<X, Theta>| / ||Theta||_{L^{p'}(S_1)} over Theta = sum_{k=1}^{K} Theta_k z^k  (Lemma 2.1(a) of the paper).
* dist_primal(X, p, K): an UPPER bound for the same distance, ||X - Q||_{L^p} at a polynomial Q obtained by
  minimizing smoothed Schatten-k objectives (k = 8, 32, 128) and then evaluated with the operator norm.
All integrals are grid means on M equally spaced points of the circle (the integrands are real-analytic, apart from
the non-smoothness of matrix norms); polynomial truncation and quadrature errors are not rigorously bounded.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
from scipy.optimize import minimize


# ------------------------------------------------------------------ spectral factorization (Bauer's method)
def bauer_HHstar(S_coef, N=400):
    """S(z) = sum_{|k|<=d} S_k z^k (dict k -> n x n, k >= 0; S_{-k} = S_k^*), positive definite on the circle.
    Returns the coefficients H_0..H_d of the outer polynomial H with S = H H^* on the circle."""
    d = max(S_coef)
    n = S_coef[0].shape[0]
    T = np.zeros(((N + 1) * n, (N + 1) * n), dtype=complex)
    for i in range(N + 1):
        for j in range(N + 1):
            k = i - j
            if abs(k) <= d:
                T[i * n:(i + 1) * n, j * n:(j + 1) * n] = S_coef[k] if k >= 0 else S_coef[-k].conj().T
    L = np.linalg.cholesky(T)
    return [L[N * n:(N + 1) * n, (N - k) * n:(N - k + 1) * n] for k in range(d + 1)]


def polyval_mat(Hs, w):
    out = np.zeros(w.shape + Hs[0].shape, dtype=complex)
    for k, Hk in enumerate(Hs):
        out = out + np.multiply.outer(w ** k, Hk)
    return out


class BNPWeird:
    def __init__(self, a=0.3, b=0.38, N=400):
        assert a > 0 and b > 0 and a * a + b * b < 0.25
        self.a, self.b = a, b
        B = {k: np.zeros((2, 2), dtype=complex) for k in range(3)}
        B[0] += np.array([[0.5, 0], [0, 0.5]])
        B[1] += np.array([[0, b], [0, 0]])            # beta = b z in entry (1,2); conj(beta) is the z^{-1} part
        B[2] += np.array([[a / 2, 0], [0, -a / 2]])   # a cos(2 theta) = (a/2)(z^2 + z^{-2})
        Bt = {k: v.T.copy() for k, v in B.items()}
        H = bauer_HHstar(Bt, N)                         # B^t = H H^*  =>  B = Psi^* Psi with Psi = H^t
        self.Psi = [h.T.copy() for h in H]
        M = 64
        z = np.exp(2j * np.pi * np.arange(M) / M)
        Pz = polyval_mat(self.Psi, z)
        A = Pz @ Pz.conj().transpose(0, 2, 1)
        c = np.fft.fft(A @ A, axis=0) / M
        self.Q = bauer_HHstar({k: c[k] for k in range(5)}, N)

    def Psi_at(self, w):
        return polyval_mat(self.Psi, w)

    def B_at(self, w):
        P = self.Psi_at(w)
        return P.conj().transpose(0, 2, 1) @ P

    def A_at(self, w):
        P = self.Psi_at(w)
        return P @ P.conj().transpose(0, 2, 1)

    def Q_at(self, w):
        return polyval_mat(self.Q, w)

    def U_at(self, w):
        return np.conj(w)[:, None, None] * np.linalg.solve(self.Q_at(w), self.A_at(w))


# ------------------------------------------------------------------ Moebius maps
def phi(r, z):
    return (z - r) / (1 - r * z)


def dphi_pow(r, z, s):
    return (1 - r * r) ** s * np.exp(-2 * s * np.log(1 - r * z))


# ------------------------------------------------------------------ FFT helpers (grid of M points, M even)
def coef_to_grid(c, M):
    pad = np.zeros((M,) + c.shape[1:], dtype=complex)
    pad[:c.shape[0]] = c
    return M * np.fft.ifft(pad, axis=0)


def grid_coefs(g):
    return np.fft.fft(g, axis=0) / g.shape[0]


def P_minus(g):
    M = g.shape[0]
    c = np.fft.fft(g, axis=0)
    c[:M // 2] = 0
    return np.fft.ifft(c, axis=0)


# ------------------------------------------------------------------ Hankel norm: lower bound by ascent
def _hankel_val_grad(x, X, q, K):
    M = X.shape[0]
    c = (x[:2 * K] + 1j * x[2 * K:]).reshape(K, 2)
    f = coef_to_grid(c, M)
    G = P_minus(np.einsum('mij,mj->mi', X, f))
    Nn = np.mean(np.sum(np.abs(G) ** 2, axis=1))
    w = grid_coefs(np.einsum('mji,mj->mi', X.conj(), G))[:K]
    af = np.sqrt(np.sum(np.abs(f) ** 2, axis=1))
    D = np.mean(af ** q)
    v = grid_coefs((af ** (q - 2))[:, None] * f)[:K]
    gN = 2 * np.concatenate([w.real.ravel(), w.imag.ravel()])
    gD = q * np.concatenate([v.real.ravel(), v.imag.ravel()])
    val = np.log(Nn) - (2.0 / q) * np.log(D)
    return val, gN / Nn - (2.0 / q) * gD / D


def hankel_norm_ascent(X, q, K, starts, maxiter=3000):
    best, bestc, vals = -np.inf, None, []
    for c0 in starts:
        x0 = np.concatenate([c0.real.ravel(), c0.imag.ravel()])
        fun = lambda x: tuple(-t for t in _hankel_val_grad(x, X, q, K))
        res = minimize(fun, x0, jac=True, method='L-BFGS-B',
                       options={'maxiter': maxiter, 'maxcor': 30, 'ftol': 1e-15, 'gtol': 1e-10})
        val = np.exp(-res.fun / 2)
        vals.append(val)
        if val > best:
            best, bestc = val, (res.x[:2 * K] + 1j * res.x[2 * K:]).reshape(K, 2)
    return best, bestc, np.array(vals)


# ------------------------------------------------------------------ distance: lower bound by the dual problem
def _dual_val_grad(x, X, p, K):
    M = X.shape[0]
    pp = p / (p - 1)
    T = (x[:4 * K] + 1j * x[4 * K:]).reshape(K, 2, 2)
    Th = coef_to_grid(np.concatenate([np.zeros((1, 2, 2), complex), T]), M)
    L = np.mean(np.trace(X @ Th, axis1=1, axis2=2)).real
    U_, s, Vh = np.linalg.svd(Th)
    nuc = s.sum(axis=1)
    R = np.mean(nuc ** pp)
    Pol = U_ @ Vh
    idx = (-np.arange(1, K + 1)) % M
    w = grid_coefs(X.transpose(0, 2, 1))[idx]
    u = grid_coefs((nuc ** (pp - 1))[:, None, None] * Pol.conj())[idx]
    gL = np.concatenate([w.real.ravel(), -w.imag.ravel()])
    gR = pp * np.concatenate([u.real.ravel(), -u.imag.ravel()])
    if L <= 0:
        return -1e3 + L, gL
    return np.log(L) - np.log(R) / pp, gL / L - gR / (pp * R)


def dist_dual(X, p, K, starts, maxiter=4000):
    best = -np.inf
    for T0 in starts:
        x0 = np.concatenate([T0.real.ravel(), T0.imag.ravel()])
        fun = lambda x: tuple(-t for t in _dual_val_grad(x, X, p, K))
        res = minimize(fun, x0, jac=True, method='L-BFGS-B',
                       options={'maxiter': maxiter, 'maxcor': 30, 'ftol': 1e-15, 'gtol': 1e-10})
        best = max(best, np.exp(-res.fun))
    return best


# ------------------------------------------------------------------ distance: upper bound by a smoothed primal
def _primal_val_grad(x, X, p, K, kexp):
    M = X.shape[0]
    Qc = (x[:4 * K] + 1j * x[4 * K:]).reshape(K, 2, 2)
    E = X - coef_to_grid(Qc, M)
    U_, s, Vh = np.linalg.svd(E)
    nrm = (s ** kexp).sum(axis=1) ** (1.0 / kexp)
    obj = np.mean(nrm ** p)
    wts = (s / nrm[:, None]) ** (kexp - 1)
    Gm = np.einsum('mai,mi,mib->mab', U_, wts, Vh)
    cc = grid_coefs((p * nrm ** (p - 1))[:, None, None] * Gm)[:K]
    return obj, -np.concatenate([cc.real.ravel(), cc.imag.ravel()])


def dist_primal(X, p, K, kexps=(8, 32, 128), maxiter=4000):
    x = np.zeros(8 * K)
    best = np.inf
    for kexp in kexps:
        res = minimize(_primal_val_grad, x, args=(X, p, K, kexp), jac=True, method='L-BFGS-B',
                       options={'maxiter': maxiter, 'maxcor': 30, 'ftol': 1e-15, 'gtol': 1e-12})
        x = res.x
        Qc = (x[:4 * K] + 1j * x[4 * K:]).reshape(K, 2, 2)
        s = np.linalg.svd(X - coef_to_grid(Qc, X.shape[0]), compute_uv=False)
        best = min(best, np.mean(s[:, 0] ** p) ** (1 / p))
    return best
