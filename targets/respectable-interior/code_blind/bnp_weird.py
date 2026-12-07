"""Numerical construction of the BNP weird function U = conj(z) Q^{-1} A (BNP Lemma 5.1, (5.1)-(5.2)) and tools.

B = [[alpha, beta], [conj(beta), 1 - alpha]], alpha = 1/2 + a cos 2t, beta = b e^{it}  (BNP Lemma 5.1 hypotheses hold:
alpha, beta, conj(beta), 1 linearly independent; alpha(1-alpha) - |beta|^2 >= 1/4 - a^2 - b^2 > 0).
B = Psi^* Psi (Psi outer, matrix polynomial), A = Psi Psi^*, A^2 = Q Q^* (Q outer), U = conj(z) Q^{-1} A.

Spectral factorization of a positive matrix trigonometric polynomial: Gram-matrix SDP
    maximize tr P_00  s.t.  P >= 0,  sum_{j-i=k} P_ij = B_k (k = 0..d);
the maximizer is the Gram matrix [Psi_0 .. Psi_d]^*[Psi_0 .. Psi_d] of the outer factor (Psi(0)^*Psi(0) is Loewner-maximal).
"""
import numpy as np
import cvxpy as cp


def left_spectral_factor(Bk, d, n=2, verbose=False):
    """Bk: list of n x n arrays B_0..B_d (B_{-k} = B_k^*). Returns list R_0..R_d with B = Psi^* Psi, Psi = sum R_j z^j outer."""
    sz = n * (d + 1)
    P = cp.Variable((sz, sz), hermitian=True)
    cons = [P >> 0]
    for k in range(d + 1):
        S = 0
        for i in range(d + 1 - k):
            S = S + P[n * i:n * i + n, n * (i + k):n * (i + k) + n]
        cons.append(S == Bk[k])
    prob = cp.Problem(cp.Maximize(cp.real(cp.trace(P[:n, :n]))), cons)
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-12, tol_gap_rel=1e-12, tol_feas=1e-12, max_iter=500)
    Pv = P.value
    Pv = (Pv + Pv.conj().T) / 2
    w, V = np.linalg.eigh(Pv)
    if verbose:
        print("   Gram eigenvalues:", np.round(w[::-1], 10))
    R = (np.sqrt(np.maximum(w[-n:], 0))[:, None] * V[:, -n:].conj().T)  # n x sz, P ~ R^* R
    return [R[:, n * j:n * j + n] for j in range(d + 1)]


def poly_eval(R, z):
    out = np.zeros((len(z),) + R[0].shape, dtype=complex)
    for j, Rj in enumerate(R):
        out += np.multiply.outer(z ** j, Rj)
    return out


def newton_refine(Bk, R, iters=8):
    """Optional: Gauss-Newton refinement of sum_i R_i^* R_{i+k} = B_k (keeps the SDP solution's branch)."""
    d = len(R) - 1
    n = R[0].shape[0]
    x = np.concatenate([r.ravel() for r in R])

    def resid(x):
        Rl = [x[n * n * j:n * n * (j + 1)].reshape(n, n) for j in range(d + 1)]
        res = []
        for k in range(d + 1):
            S = sum(Rl[i].conj().T @ Rl[i + k] for i in range(d + 1 - k))
            res.append((S - Bk[k]).ravel())
        return np.concatenate(res)

    for _ in range(iters):
        r0 = resid(x)
        # complex-step-free real Jacobian on (Re x, Im x)
        eps = 1e-7
        xr = np.concatenate([x.real, x.imag])
        J = np.zeros((2 * len(r0), len(xr)))
        for t in range(len(xr)):
            xp = xr.copy()
            xp[t] += eps
            xc = xp[:len(x)] + 1j * xp[len(x):]
            dr = (resid(xc) - r0) / eps
            J[:, t] = np.concatenate([dr.real, dr.imag])
        step, *_ = np.linalg.lstsq(J, -np.concatenate([r0.real, r0.imag]), rcond=None)
        xr = xr + step
        x = xr[:len(x)] + 1j * xr[len(x):]
    return [x[n * n * j:n * n * (j + 1)].reshape(n, n) for j in range(d + 1)]


def build_U(a=0.2, b=0.2, M=4096, verbose=True):
    zeta = np.exp(2j * np.pi * np.arange(M) / M)
    B0 = np.array([[0.5, 0], [0, 0.5]], dtype=complex)
    B1 = np.array([[0, b], [0, 0]], dtype=complex)        # coefficient of z^1 (beta = b z in entry (1,2))
    B2 = np.array([[a / 2, 0], [0, -a / 2]], dtype=complex)
    Bk = [B0, B1, B2]
    R = left_spectral_factor(Bk, 2, verbose=verbose)
    R = newton_refine(Bk, R)
    Psi = poly_eval(R, zeta)
    Bgrid = (np.multiply.outer(np.ones(M), B0) + np.multiply.outer(zeta, B1) + np.multiply.outer(zeta.conj(), B1.conj().T)
             + np.multiply.outer(zeta ** 2, B2) + np.multiply.outer(zeta.conj() ** 2, B2.conj().T))
    err_B = np.max(np.abs(np.conj(np.transpose(Psi, (0, 2, 1))) @ Psi - Bgrid))
    # outer check: zeros of det Psi outside closed disc
    detc = np.polynomial.polynomial.polyfromroots([])  # placeholder
    # det Psi(z) as polynomial: evaluate on circle and fit
    zz = np.exp(2j * np.pi * np.arange(64) / 64)
    dets = np.linalg.det(poly_eval(R, zz))
    coef = np.fft.fft(dets) / 64
    deg = 4
    roots_Psi = np.roots(coef[:deg + 1][::-1])
    # A = Psi Psi^*: coefficients A_k = sum_{i-j=k} R_i R_j^*, k=-2..2
    Ak = {k: sum(R[i] @ R[i - k].conj().T for i in range(3) if 0 <= i - k <= 2) for k in range(-2, 3)}
    # C = A^2 coefficients, k=-4..4
    Ck = {k: sum(Ak[i] @ Ak[k - i] for i in range(-2, 3) if -2 <= k - i <= 2) for k in range(-4, 5)}
    # conj(A^2)(zeta) has coefficients conj(C_{-k})
    Cpk = [np.conj(Ck[-k]) for k in range(5)]
    R2 = left_spectral_factor(Cpk, 4, verbose=verbose)
    R2 = newton_refine(Cpk, R2)
    Qc = [r.T for r in R2]   # Q = Psi_2^t
    Q = poly_eval(Qc, zeta)
    A = Psi @ np.conj(np.transpose(Psi, (0, 2, 1)))
    err_A2 = np.max(np.abs(Q @ np.conj(np.transpose(Q, (0, 2, 1))) - A @ A))
    dets2 = np.linalg.det(poly_eval(Qc, zz))
    coef2 = np.fft.fft(dets2) / 64
    roots_Q = np.roots(coef2[:9][::-1])
    U = zeta.conj()[:, None, None] * np.linalg.solve(Q, A)
    UH = np.conj(np.transpose(U, (0, 2, 1)))
    err_unit = np.max(np.abs(UH @ U - np.eye(2)))
    G_U = A @ UH          # dual extremal function, should equal z Q
    err_G = np.max(np.abs(G_U - zeta[:, None, None] * Q))
    trA = np.real(np.trace(A, axis1=1, axis2=2))
    if verbose:
        print(f"   |Psi^*Psi - B|_max = {err_B:.2e};  min |root det Psi| = {np.min(np.abs(roots_Psi)):.4f} (>1 => outer)")
        print(f"   |QQ^* - A^2|_max = {err_A2:.2e};  min |root det Q| = {np.min(np.abs(roots_Q)):.4f} (>1 => outer)")
        print(f"   |U^*U - I|_max = {err_unit:.2e};  |A U^* - zQ|_max = {err_G:.2e};  tr A in [{trA.min():.12f}, {trA.max():.12f}]")
        cU = np.fft.fft(U, axis=0) / M
        mags = np.max(np.abs(cU), axis=(1, 2))
        print(f"   Fourier tail of U: max|coef| for |k| in [M/4, M/2]: {np.max(mags[M // 4: 3 * M // 4]):.2e}")
        # p.b.a. certificate: <U, G_U> and ||G_U||_{S_1} pointwise
        sv = np.linalg.svd(G_U, compute_uv=False)
        print(f"   <U, G_U> = {np.mean(np.trace(U @ G_U, axis1=1, axis2=2)):.12f};  ||G_U(zeta)||_S1 in [{sv.sum(1).min():.10f}, {sv.sum(1).max():.10f}];  rank G_U = 2 (s_2 min = {sv[:, 1].min():.4f})")
        print(f"   G_U in H^inf_0: max |coef k<=0| = {max(np.max(np.abs(np.fft.fft(G_U, axis=0)[M // 2:] / M)), np.max(np.abs(np.fft.fft(G_U, axis=0)[0] / M))):.2e}")
    return dict(zeta=zeta, U=U, G_U=G_U, A=A, Q=Q, Psi=Psi)
