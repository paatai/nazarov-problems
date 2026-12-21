"""Audit check of Lemma K (K1), (K2) on finite-dimensional, non-commuting examples.

For real symmetric A (possibly indefinite, singular, multi-scale) and real P0 with ||P0|| = gamma,
the symbol m(w) = (i w A + I - P0)^{-1} is rational in s = i w with simple poles s_k (generic case):
    m(s) = sum_k R_k / (s - s_k) + m_inf,   R_k = w_k z_k^* / (z_k^* A w_k),
and the off-diagonal kernel is
    K(t) = sum_{Re s_k<0} R_k e^{s_k t} 1_{t>0} - sum_{Re s_k>0} R_k e^{s_k t} 1_{t<0}.
We check: (a) the partial-fraction formula against direct inversion at random w (validates R_k, m_inf);
(b) the identity K'(t) A = -K(t)(I-P0) for t != 0 (relative residual);
(c) scale-invariant sizes sup_t |t| ||K(t)|| and sup_t t^2 ||K'(t)|| as the number of scales grows
    (Lemma K says these are bounded by constants depending only on gamma).
Run: nice -n 10 python3 check_kernel_pencil.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
import scipy.linalg as sla

rng = np.random.default_rng(20261221)


def random_P0(d, gamma):
    M = rng.standard_normal((d, d))
    return gamma * M / np.linalg.norm(M, 2)


def pencil_kernel(A, P0):
    d = A.shape[0]
    B = np.eye(d) - P0
    # (I-P0) w = mu A w  ->  s = -mu solves (sA + I - P0) w = 0
    mu, zl, wr = sla.eig(B, A, left=True, right=True)
    fin = np.isfinite(mu) & (np.abs(mu) < 1e12)
    s = -mu[fin]
    W = wr[:, fin]
    Z = zl[:, fin]
    R = []
    for k in range(len(s)):
        w = W[:, k]
        z = Z[:, k]
        R.append(np.outer(w, z.conj()) / (z.conj() @ A @ w))
    return s, R


def m_direct(A, P0, w):
    d = A.shape[0]
    return np.linalg.inv(1j * w * A + np.eye(d) - P0)


def K_of_t(s, R, t):
    d = R[0].shape[0] if R else 1
    K = np.zeros((d, d), complex)
    Kp = np.zeros((d, d), complex)
    for sk, Rk in zip(s, R):
        if t > 0 and sk.real < 0:
            K += Rk * np.exp(sk * t)
            Kp += sk * Rk * np.exp(sk * t)
        if t < 0 and sk.real > 0:
            K -= Rk * np.exp(sk * t)
            Kp -= sk * Rk * np.exp(sk * t)
    return K, Kp


def run_case(A, P0, label, tgrid):
    s, R = pencil_kernel(A, P0)
    d = A.shape[0]
    # (a) partial fractions: m_inf from a large w, then test at moderate w
    wbig = 1e9
    minf = m_direct(A, P0, wbig) - sum(Rk / (1j * wbig - sk) for sk, Rk in zip(s, R))
    err_pf = 0.0
    for w in rng.standard_normal(5) * 3:
        lhs = m_direct(A, P0, w)
        rhs = minf + sum(Rk / (1j * w - sk) for sk, Rk in zip(s, R))
        err_pf = max(err_pf, np.linalg.norm(lhs - rhs, 2) / max(1.0, np.linalg.norm(lhs, 2)))
    # (b), (c)
    res_K2 = 0.0
    supK = 0.0
    supKp = 0.0
    for t in tgrid:
        K, Kp = K_of_t(s, R, t)
        lhs = Kp @ A
        rhs = -K @ (np.eye(d) - P0)
        scale = max(np.linalg.norm(K, 2), np.linalg.norm(Kp, 2) * np.linalg.norm(A, 2), 1e-300)
        res_K2 = max(res_K2, np.linalg.norm(lhs - rhs, 2) / scale)
        supK = max(supK, abs(t) * np.linalg.norm(K, 2))
        supKp = max(supKp, t * t * np.linalg.norm(Kp, 2))
    print(f"{label:58s} poles={len(s):3d} pf_err={err_pf:.1e} K2_relres={res_K2:.1e} "
          f"sup|t||K|={supK:.3f} sup t^2|K'|={supKp:.3f}")
    return supK, supKp


if __name__ == "__main__":
    tgrid = np.concatenate([-np.logspace(-8, 3, 400), np.logspace(-8, 3, 400)])
    for gamma in (0.5, 0.9):
        print(f"--- gamma = {gamma}")
        for nscales in (2, 4, 8, 12):
            worstK = worstKp = 0.0
            for trial in range(10):
                d = nscales + 2
                # multi-scale, indefinite, with a kernel direction, in a random (non-commuting) basis
                ev = np.array([(-1) ** rng.integers(2) * 2.0 ** (-rng.integers(0, 2 * nscales)) for _ in range(nscales)]
                              + [0.0, 1.0])
                U, _ = np.linalg.qr(rng.standard_normal((d, d)))
                A = U @ np.diag(ev) @ U.T
                A = (A + A.T) / 2
                P0 = random_P0(d, gamma)
                sK, sKp = run_case(A, P0, f"nscales={nscales} trial={trial} (indef, singular)", tgrid)
                worstK, worstKp = max(worstK, sK), max(worstKp, sKp)
            print(f"   worst over trials: sup|t||K|={worstK:.3f}, sup t^2|K'|={worstKp:.3f}")
        # degenerate sanity: A = 0 (K must vanish off 0)
        d = 4
        P0 = random_P0(d, gamma)
        s, R = pencil_kernel(np.zeros((d, d)), P0)
        print(f"A=0: number of finite poles = {len(s)} (expected 0, so K = 0 off t = 0)")
