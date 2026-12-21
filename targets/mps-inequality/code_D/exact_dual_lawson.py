"""Exact dual constant nu(Lambda, u) of constructor_D.md, Claim 1, for the dyadic sets of Question q:dyadic.

nu(Lambda, u) = min { ||T||_{L^inf(I)} : int_I e_lambda T = u_lambda / R(lambda), lambda in Lambda },
and inf_a rho(Lambda, a) = 1 / max_u nu(Lambda, u).  Here T is a trigonometric polynomial of period 1,
T = sum_{|n| <= NT} t_n e_n, so int_I e_lambda T = sum_n t_n sinc(lambda + n); the sup norm is taken on a grid
of 8(2NT+1) points.  Lawson's algorithm gives a bracket for this discretized problem (lower bound from the
weighted L^2 dual, upper bound from the iterate).  No ansatz: this is the quantity that decides C(1) > 0.

Usage: python3 exact_dual_lawson.py m [half|int] [worst|alt|one] [iters] [NT_factor]
"""
import sys, time
import numpy as np
import scipy.linalg as sl
from qjunction_lawson import toeplitz_from_weights


def build(m, thetas='half', kind='worst', ntf=2.0, Mf=8):
    lam, blk = [], []
    for i in range(1, m + 1):
        th = 0.5 * (i % 2 == 0) if thetas == 'half' else 0.0
        n = np.arange(2 ** i, 2 ** (i + 1) - 1, dtype=float)
        lam.append(n + th); blk.append(np.full(len(n), i))
    lam = np.concatenate(lam); blk = np.concatenate(blk)
    R = np.arange(1, len(lam) + 1, dtype=float)
    if kind == 'worst':
        u = np.exp(1j * np.pi * lam) * (1j) ** blk
    elif kind == 'alt':
        u = np.exp(1j * np.pi * lam)
    elif kind == 'one':
        u = np.ones(len(lam), dtype=complex)
    else:
        raise ValueError(kind)
    NT = int(ntf * lam.max()) + 8
    n = np.arange(-NT, NT + 1)
    A = np.sinc(lam[:, None] + n[None, :]).astype(complex)
    A *= (R * np.conj(u))[:, None]
    K = 2 * NT
    M = int(Mf * (K + 1))
    return dict(lam=lam, R=R, u=u, A=A, b=np.ones(len(lam), dtype=complex), K=K, M=M, NT=NT)


def lawson(S, iters=300, p=1.0, tol=2e-3, verbose=False):
    A, b, K, M = S['A'], S['b'], S['K'], S['M']
    wt = np.ones(M) / M
    best_up, best_low = np.inf, 0.0
    AH = A.conj().T
    for it in range(iters):
        Q = toeplitz_from_weights(wt, K, M)
        reg = 1e-13 * np.trace(Q).real / (K + 1)
        L = sl.cho_factor(Q + reg * np.eye(K + 1), lower=True)
        X = sl.cho_solve(L, AH)
        lam_ = np.linalg.solve(A @ X, b)
        phi = np.real(np.vdot(lam_, b))
        best_low = max(best_low, np.sqrt(max(phi, 0.0)))
        g = X @ lam_                         # coefficients of e_{n}, n = -NT..NT; |T| = |sum g_k e_k|
        G = np.fft.fft(np.concatenate([g, np.zeros(M - K - 1)]).conj()).conj()
        e = np.abs(G)
        best_up = min(best_up, e.max())
        if verbose and it % 50 == 0:
            print(f"   it={it} lower={best_low:.4f} upper={best_up:.4f}", flush=True)
        wt = wt * e ** p
        wt /= wt.sum()
        if best_up - best_low < tol * best_up:
            break
    return best_low, best_up, it, lam_, g


if __name__ == '__main__':
    m = int(sys.argv[1])
    th = sys.argv[2] if len(sys.argv) > 2 else 'half'
    kind = sys.argv[3] if len(sys.argv) > 3 else 'worst'
    iters = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    ntf = float(sys.argv[5]) if len(sys.argv) > 5 else 2.0
    t0 = time.time()
    S = build(m, th, kind, ntf)
    low, up, it, _, _ = lawson(S, iters)
    print(f"m={m} N={len(S['lam'])} thetas={th} targets={kind} NT={S['NT']}: nu in [{low:.4f}, {up:.4f}] "
          f"-> 1/nu in [{1/up:.4f}, {1/low:.4f}]  iters={it+1} time={time.time()-t0:.0f}s", flush=True)
