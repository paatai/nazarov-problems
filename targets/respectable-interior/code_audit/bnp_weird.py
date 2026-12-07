"""Independent numerics for the hostile audit of constructor_A (respectable-interior).

Builds an explicit weird 2x2 function U of Baratchart-Nazarov-Peller (Thm 5.4) by matrix spectral factorization,
and provides:
  * hankel_norm_ascent(X, q): lower bound for ||H_X : H^q(C^2) -> H^2_-(C^2)|| (multi-start L-BFGS over polynomials),
  * dist_dual(X, p): lower bound for dist_{L^p}(X, H^p(M_2)) (operator norm), via the dual problem over H^{p'}_0(S_1),
  * dist_primal(X, p): upper bound for the same distance (smoothed primal, then evaluated with the true operator norm).
Evidence only (finite-dimensional truncations, quadrature on a uniform grid).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
from scipy.optimize import minimize


# ---------------------------------------------------------------- spectral factorization (Bauer's method)
def bauer_HHstar(S_coef, N=400):
    """S(z) = sum_{k=-d}^{d} S_k z^k (dict k -> 2x2), positive definite on T.  Returns H_0..H_d (outer, analytic)
    with S = H H^* on T, via the Cholesky factor of the block Toeplitz matrix [S_{i-j}]."""
    d = max(S_coef)
    n = S_coef[0].shape[0]
    T = np.zeros(((N + 1) * n, (N + 1) * n), dtype=complex)
    for i in range(N + 1):
        for j in range(N + 1):
            k = i - j
            if abs(k) <= d:
                T[i * n:(i + 1) * n, j * n:(j + 1) * n] = S_coef[k] if k >= 0 else S_coef[-k].conj().T
    L = np.linalg.cholesky(T)
    H = [L[N * n:(N + 1) * n, (N - k) * n:(N - k + 1) * n] for k in range(d + 1)]
    return H


def polyval_mat(Hs, w):
    """sum_k H_k w^k for an array w; returns shape (len(w), n, n)."""
    out = np.zeros(w.shape + Hs[0].shape, dtype=complex)
    for k, Hk in enumerate(Hs):
        out = out + np.multiply.outer(w ** k, Hk)
    return out


class BNPWeird:
    """B = [[alpha, beta], [conj beta, 1 - alpha]], alpha = 1/2 + a cos(2 theta), beta = b z  (BNP Lemma 5.1).
    B = Psi^* Psi (Psi outer), A = Psi Psi^*, A^2 = Q Q^* (Q outer), U = zbar Q^{-1} A."""

    def __init__(self, a=0.3, b=0.25, N=400, ka=2, jb=1):
        """alpha = 1/2 + a cos(ka theta), beta = b z^jb (ka != jb, both >= 1: alpha, beta, conj beta, 1 independent)."""
        self.a, self.b = a, b
        d = max(ka, jb)
        B = {k: np.zeros((2, 2), dtype=complex) for k in range(d + 1)}
        B[0] += np.array([[0.5, 0], [0, 0.5]])
        B[jb] += np.array([[0, b], [0, 0]])                         # beta = b z^jb sits in entry (1,2)
        B[ka] += np.array([[a / 2, 0], [0, -a / 2]])
        # entry (2,1) = conj(beta) is the coefficient of z^{-jb}, i.e. B_{-jb} = B_jb^*; Toeplitz builder uses B_{-k}=B_k^*.
        Bt = {k: v.T.copy() for k, v in B.items()}
        H = bauer_HHstar(Bt, N)                                       # B^t = H H^*  =>  B = Psi^* Psi with Psi = H^t
        self.Psi = [h.T.copy() for h in H]
        self.B = B
        # A = Psi Psi^* is a trig polynomial of degree 2; A^2 of degree 4.  Get coefficients by FFT on a grid.
        M = 64
        z = np.exp(2j * np.pi * np.arange(M) / M)
        Pz = polyval_mat(self.Psi, z)
        A = Pz @ Pz.conj().transpose(0, 2, 1)
        A2 = A @ A
        c = np.fft.fft(A2, axis=0) / M
        A2coef = {k: c[k] for k in range(2 * d + 1)}
        self.Q = bauer_HHstar(A2coef, N)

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
        """U(w) = conj(w) Q(w)^{-1} A(w) for |w| = 1."""
        return np.conj(w)[:, None, None] * np.linalg.solve(self.Q_at(w), self.A_at(w))


# ---------------------------------------------------------------- Moebius transport
def phi(r, z):
    return (z - r) / (1 - r * z)


def dphi_pow(r, z, s):
    return (1 - r * r) ** s * np.exp(-2 * s * np.log(1 - r * z))


# ---------------------------------------------------------------- FFT helpers (grid of M points, M even)
def coef_to_grid(c, M):
    """c: (K, ...) coefficients of z^0..z^{K-1}; returns samples on the M-grid."""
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


# ---------------------------------------------------------------- Hankel norm, lower bound by ascent
def hankel_ratio_and_grad(x, X, q, K):
    M = X.shape[0]
    c = (x[:2 * K] + 1j * x[2 * K:]).reshape(K, 2)
    f = coef_to_grid(c, M)                                        # (M, 2)
    G = P_minus(np.einsum('mij,mj->mi', X, f))
    Nn = np.mean(np.sum(np.abs(G) ** 2, axis=1))
    w = grid_coefs(np.einsum('mji,mj->mi', X.conj(), G))[:K]      # (X^* G)^_k, k = 0..K-1
    af = np.sqrt(np.sum(np.abs(f) ** 2, axis=1))
    D = np.mean(af ** q)
    v = grid_coefs((af ** (q - 2))[:, None] * f)[:K]
    gN = 2 * np.concatenate([w.real.ravel(), w.imag.ravel()])
    gD = q * np.concatenate([v.real.ravel(), v.imag.ravel()])
    val = np.log(Nn) - (2.0 / q) * np.log(D)
    grad = gN / Nn - (2.0 / q) * gD / D
    return val, grad


def hankel_norm_ascent(X, q, K, starts, maxiter=3000, rng=None):
    """Returns (best lower bound for ||H_X||, best coefficient array).  starts: list of (K,2) complex arrays."""
    best, bestc = -np.inf, None
    for c0 in starts:
        x0 = np.concatenate([c0.real.ravel(), c0.imag.ravel()])
        fun = lambda x: tuple(-t for t in hankel_ratio_and_grad(x, X, q, K))
        res = minimize(fun, x0, jac=True, method='L-BFGS-B', options={'maxiter': maxiter, 'maxcor': 30,
                                                                         'ftol': 1e-15, 'gtol': 1e-10})
        val = np.exp(-res.fun / 2)
        if val > best:
            best, bestc = val, (res.x[:2 * K] + 1j * res.x[2 * K:]).reshape(K, 2)
    return best, bestc


# ---------------------------------------------------------------- distance, lower bound by the dual problem
def dual_ratio_and_grad(x, X, p, K):
    """Theta = sum_{k=1}^{K} Theta_k z^k; value log Re<X,Theta> - (1/p') log mean ||Theta||_{S1}^{p'}."""
    M = X.shape[0]
    pp = p / (p - 1)
    T = (x[:4 * K] + 1j * x[4 * K:]).reshape(K, 2, 2)
    Tc = np.concatenate([np.zeros((1, 2, 2), complex), T])
    Th = coef_to_grid(Tc, M)                                      # (M,2,2)
    L = np.mean(np.trace(X @ Th, axis1=1, axis2=2)).real
    U_, s, Vh = np.linalg.svd(Th)
    nuc = s.sum(axis=1)
    R = np.mean(nuc ** pp)
    Pol = U_ @ Vh                                                 # polar factor (full rank a.e.)
    # w_k = mean(X^t z^k) = (X^t)^_{-k};  u_k = (nuc^{p'-1} conj(Pol))^_{-k}
    cX = grid_coefs(X.transpose(0, 2, 1))
    cP = grid_coefs((nuc ** (pp - 1))[:, None, None] * Pol.conj())
    idx = (-np.arange(1, K + 1)) % M
    w = cX[idx]
    u = cP[idx]
    gL = np.concatenate([w.real.ravel(), -w.imag.ravel()])
    gR = pp * np.concatenate([u.real.ravel(), -u.imag.ravel()])
    if L <= 0:
        return -1e3 + L, gL
    val = np.log(L) - np.log(R) / pp
    grad = gL / L - gR / (pp * R)
    return val, grad


def dist_dual(X, p, K, starts, maxiter=4000):
    best, bestT = -np.inf, None
    for T0 in starts:
        x0 = np.concatenate([T0.real.ravel(), T0.imag.ravel()])
        fun = lambda x: tuple(-t for t in dual_ratio_and_grad(x, X, p, K))
        res = minimize(fun, x0, jac=True, method='L-BFGS-B', options={'maxiter': maxiter, 'maxcor': 30,
                                                                         'ftol': 1e-15, 'gtol': 1e-10})
        val = np.exp(-res.fun)
        if val > best:
            best, bestT = val, (res.x[:4 * K] + 1j * res.x[4 * K:]).reshape(K, 2, 2)
    return best, bestT


# ---------------------------------------------------------------- distance, upper bound by a smoothed primal
def primal_obj_and_grad(x, X, p, K, kexp):
    """Q = sum_{k=0}^{K-1} Q_k z^k; objective mean ||X - Q||_{S_kexp}^p (>= operator-norm objective)."""
    M = X.shape[0]
    Qc = (x[:4 * K] + 1j * x[4 * K:]).reshape(K, 2, 2)
    E = X - coef_to_grid(Qc, M)
    U_, s, Vh = np.linalg.svd(E)
    sk = (s ** kexp).sum(axis=1)
    nrm = sk ** (1.0 / kexp)
    obj = np.mean(nrm ** p)
    # d nrm = sum_i (s_i/nrm)^{k-1} Re(u_i^* dE v_i)
    wts = (s / nrm[:, None]) ** (kexp - 1)
    Gm = np.einsum('mai,mi,mib->mab', U_, wts, Vh)               # sum_i w_i u_i v_i^*
    coefE = (p * nrm ** (p - 1))[:, None, None] * Gm             # d obj = Re mean tr(coefE^* dE)
    # dE = -dQ;  d obj = -Re sum_k <(coefE)^_k, dQ_k>_F  (Frobenius, conj on first)
    cc = grid_coefs(coefE)[:K]
    g = -np.concatenate([cc.real.ravel(), cc.imag.ravel()])
    return obj, g


def opnorm_obj(X, Qc, p):
    M = X.shape[0]
    E = X - coef_to_grid(Qc, M)
    s = np.linalg.svd(E, compute_uv=False)
    return np.mean(s[:, 0] ** p)


def dist_primal(X, p, K, Q0=None, kexps=(8, 32, 128), maxiter=4000):
    x = np.zeros(8 * K) if Q0 is None else np.concatenate([Q0.real.ravel(), Q0.imag.ravel()])
    best = np.inf
    bestQ = None
    for kexp in kexps:
        res = minimize(primal_obj_and_grad, x, args=(X, p, K, kexp), jac=True, method='L-BFGS-B',
                       options={'maxiter': maxiter, 'maxcor': 30, 'ftol': 1e-15, 'gtol': 1e-12})
        x = res.x
        Qc = (x[:4 * K] + 1j * x[4 * K:]).reshape(K, 2, 2)
        val = opnorm_obj(X, Qc, p) ** (1 / p)
        if val < best:
            best, bestQ = val, Qc
    return best, bestQ
