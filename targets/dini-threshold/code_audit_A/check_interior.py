"""Audit check of Lemma I (interior estimate, uniform in A, no commutation).

Homogeneous solutions of (Av)' + (I-P0)v = 0 on W_1 = (-1,1): v = sum_k c_k e^{s_k t} w_k over the finite
eigenvalues of the pencil s A + I - P0 (A symmetric, possibly indefinite and singular; index one because
Re(I-P0) >= 1-gamma). We compute the best constant of the L2 consequence of Lemma I,
    C2(A,P0) := sup_v  max_{|t|<=1/2} ||v'(t)|| / min_q ||v - q||_{L2(W_1)}     (Lemma I gives C2 <= sqrt(2) C_I),
exactly (up to quadrature) as a norm of a matrix, for multi-scale spectra |lambda| in [2^-n, 2^n] and several
non-commuting P0 (random, orthogonal, Hilbert couplings in both orientations, shifts, bipartite Hilbert).
Lemma I predicts: bounded by a constant depending only on gamma, whatever n is.
Run: nice -n 10 python3 check_interior.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
import scipy.linalg as sla

rng = np.random.default_rng(7)


def quad_grid(levels=20, npts=10):
    """Gauss-Legendre on dyadic intervals clustered at both ends of (-1,1)."""
    x, w = np.polynomial.legendre.leggauss(npts)
    cuts = [0.0] + [2.0 ** (-j) for j in range(levels, 0, -1)] + [1.0]   # distances from the end point
    ts, ws = [], []
    for a, b in zip(cuts[:-1], cuts[1:]):
        mid, half = (a + b) / 2, (b - a) / 2
        for sgn in (-1, 1):
            # distance from the end point sgn*1
            d = mid + half * x
            ts.append(sgn * (1 - d))
            ws.append(half * w)
    return np.concatenate(ts), np.concatenate(ws)


T, WQ = quad_grid()
TSTAR = np.linspace(-0.5, 0.5, 41)


def C2(A, P0):
    d = A.shape[0]
    B = np.eye(d) - P0
    mu, V = sla.eig(B, -A)          # (I-P0) w = -s A w
    fin = np.isfinite(mu) & (np.abs(mu) < 1e10)
    s = mu[fin]
    W = V[:, fin]
    W = W / np.linalg.norm(W, axis=0, keepdims=True)
    shift = np.where(s.real < 0, 1.0, -1.0)          # normalise to size 1 at the end where the mode is largest
    # real basis: real and imaginary parts
    def basis(t, deriv):
        E = np.exp(s[None, :] * (t[:, None] + shift[None, :]))
        if deriv:
            E = E * s[None, :]
        M = W[None, :, :] * E[:, None, :]            # (nt, d, r)
        return np.concatenate([M.real, M.imag], axis=2)
    Phi = basis(T, False)
    r2 = Phi.shape[2]
    X = (np.sqrt(WQ)[:, None, None] * (Phi - np.tensordot(WQ, Phi, axes=(0, 0))[None] / 2.0)).reshape(-1, r2)
    cn = np.linalg.norm(X, axis=0)
    keep = cn > 1e-14 * cn.max()
    X = X[:, keep] / cn[keep]
    U, S, Vt = np.linalg.svd(X, full_matrices=False)
    good = S > 1e-11 * S[0]
    R = (Vt[good].T / S[good])                       # c = R y with ||X c|| = ||y||
    D = basis(TSTAR, True)[:, :, keep] / cn[keep]
    best = 0.0
    for k in range(len(TSTAR)):
        best = max(best, np.linalg.norm(D[k] @ R, 2))
    return best


def hilbert(n):
    j = np.arange(n)
    D = j[:, None] - j[None, :]
    H = np.zeros((n, n))
    H[D != 0] = 1.0 / D[D != 0]
    return H


def bip(n):
    Q = np.zeros((n, n))
    for a in range(n // 2):
        for b in range(n // 2):
            if 2 * b + 1 < n:
                Q[2 * a, 2 * b + 1] = 1 / np.pi / (b - a + 0.5)
    return Q


def couplings(d, gamma):
    H = hilbert(d)
    S = np.diag(np.ones(d - 1), -1)
    G = rng.standard_normal((d, d))
    O, _ = np.linalg.qr(rng.standard_normal((d, d)))
    Q = bip(d)
    return {
        "0": np.zeros((d, d)), "gamma I": gamma * np.eye(d), "-gamma I": -gamma * np.eye(d),
        "Gauss": gamma * G / np.linalg.norm(G, 2), "orth": gamma * O,
        "Hilb": gamma * H / np.linalg.norm(H, 2), "Hilb^T": gamma * H.T / np.linalg.norm(H, 2),
        "shift": gamma * S, "shift^T": gamma * S.T, "bip^T": gamma * Q.T / np.linalg.norm(Q, 2),
        "bip": gamma * Q / np.linalg.norm(Q, 2),
    }


if __name__ == "__main__":
    for gamma in (0.5, 0.9):
        print(f"--- gamma={gamma}: C2 (max over sign patterns; spectrum ordered by scale, plus one kernel direction)")
        for n in (2, 4, 6, 8, 10):
            res = {}
            for trial in range(4):
                lam = 2.0 ** np.arange(-n, n + 1)
                if trial > 0:
                    lam = lam * rng.choice([-1.0, 1.0], size=lam.size)
                lam = np.append(lam, 0.0)
                order = np.argsort(-np.abs(lam))
                lam = lam[order]
                A = np.diag(lam)
                for name, P0 in couplings(len(lam), gamma).items():
                    res[name] = max(res.get(name, 0.0), C2(A, P0))
            print(f"n={n:2d} (scales 2^-{n}..2^{n}): " + "  ".join(f"{k}={v:.2f}" for k, v in res.items()), flush=True)
