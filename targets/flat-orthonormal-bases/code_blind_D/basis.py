# Curated by Paata Ivanisvili
"""Numerical model of blind_reconstruction_D.md (floating point; tests only, not part of the proof).

H(Z) on J=(0,T) in L^2(J).  An orthonormal basis q_1..q_N adapted to a chain H(Z_1) c H(Z_2) c ... is built: q_j is the normalised component orthogonal to
q_1..q_(j-1) of one of the functions e^{i zeta_j x}, R q_(j-1), where u = R f solves u' - i zeta_j u = i f with u(0)=0 or with u(T)=0.  All of them lie in H(Z_j);
the one with the largest relative orthogonal component is taken.
Functions are represented by their values at Chebyshev points on panels; integration by Clenshaw-Curtis."""
import numpy as np
def cheb(n):
    x = np.cos(np.pi * np.arange(n) / (n - 1)); c = np.ones(n); c[0] = c[-1] = 2; c *= (-1.0) ** np.arange(n); X = np.tile(x, (n, 1)).T; dX = X - X.T
    D = np.outer(c, 1 / c) / (dX + np.eye(n)); D -= np.diag(D.sum(1)); k = np.arange(n); w = np.zeros(n); N = n - 1; v = np.ones(N - 1); th = np.pi * k / N
    for m in range(1, N // 2 + (N % 2)): v -= 2 * np.cos(2 * m * th[1:-1]) / (4 * m * m - 1)
    if N % 2 == 0: w[0] = w[-1] = 1 / (N * N - 1); v -= np.cos(N * th[1:-1]) / (N * N - 1)
    else: w[0] = w[-1] = 1 / N ** 2
    w[1:-1] = 2 * v / N; return x[::-1], D[::-1, ::-1], w[::-1]
class Space:
    def __init__(s, Z, T, panels, n=24):
        """panels: increasing break points from 0 to T"""
        s.Z, s.T, s.N = list(Z), T, len(Z); xc, Dc, wc = cheb(n); s.n, s.p = n, len(panels) - 1; h = np.diff(panels); s.h = h; s.Dc = Dc
        s.x = np.concatenate([panels[i] + (xc + 1) / 2 * h[i] for i in range(s.p)]); s.w = np.concatenate([wc * h[i] / 2 for i in range(s.p)]); s.d = np.minimum(s.x, T - s.x)
        Q = np.zeros((s.N, len(s.x)), complex); f = np.exp(1j * s.Z[0] * (s.x - (0 if s.Z[0].imag >= 0 else T)) if True else 0); Q[0] = f / s.nrm(f)
        s.loss = 1.0
        for j in range(1, s.N):
            z = s.Z[j]; b = z.imag * T; best = (-1, None)      # the integral operators are used only in directions in which they do not overflow
            cand = [np.exp(1j * z * (s.x - (0 if b >= 0 else T)))] + ([s.solve(z, Q[j - 1], True)] if b > -40 else []) + ([s.solve(z, Q[j - 1], False)] if b < 40 else [])
            for f in cand:
                f = f / s.nrm(f); g = f - (Q[:j].conj() * s.w @ f) @ Q[:j]; r = s.nrm(g)
                if r > best[0]: best = (r, g)
            f = best[1]; s.loss = min(s.loss, best[0])
            for _ in range(3): f = f - (Q[:j].conj() * s.w @ f) @ Q[:j]; f /= s.nrm(f)
            Q[j] = f
        s.Q = Q; s.DQ = np.array([-1j * s.der(q) for q in Q])
        s.e0 = Q.T @ Q[:, 0].conj(); s.eT = Q.T @ Q[:, -1].conj(); s.D = (Q.conj() * s.w) @ s.DQ.T      # D_{jk} = <D q_k, q_j>
    def nrm(s, f): return np.sqrt((abs(f) ** 2 * s.w).sum())
    def der(s, f): return ((s.Dc @ f.reshape(s.p, s.n).T).T * (2 / s.h)[:, None]).ravel()
    def solve(s, z, f, fwd=True):                         # panel by panel, collocation
        F = f.reshape(s.p, s.n).astype(complex); U = np.zeros_like(F); val = 0
        for i in (range(s.p) if fwd else range(s.p - 1, -1, -1)):
            M = s.Dc * (2 / s.h[i]) - 1j * z * np.eye(s.n); r = 1j * F[i]; k = 0 if fwd else s.n - 1; M = M.astype(complex); r = r.copy(); M[k] = 0; M[k, k] = 1; r[k] = val; U[i] = np.linalg.solve(M, r); val = U[i][-1 if fwd else 0]
        return U.ravel()
    def basis(s, eta1, eta2):
        """orthonormal eigenvectors of A_eta = (D+D^*)/2 + eta1 e0 e0^* + eta2 eT eT^* ; rows: values of u_l"""
        a0, aT = s.Q[:, 0].conj(), s.Q[:, -1].conj()       # coordinates of e_0, e_T
        A = (s.D + s.D.conj().T) / 2 + eta1 * np.outer(a0, a0.conj()) + eta2 * np.outer(aT, aT.conj()); t, V = np.linalg.eigh(A); return t, V.T @ s.Q
    def checks(s):
        I = np.eye(s.N); G = (s.Q.conj() * s.w) @ s.Q.T; a0, aT = s.Q[:, 0].conj(), s.Q[:, -1].conj()
        r1 = abs(G - I).max(); r2 = abs(s.D - s.D.conj().T - 1j * (np.outer(a0, a0.conj()) - np.outer(aT, aT.conj()))).max() / max(1, abs(s.D).max())
        r3 = s.nrm(s.DQ[-1] - s.D[:, -1] @ s.Q) / max(1, abs(s.D).max())          # invariance of H under D
        n1 = (s.x * abs(s.e0) ** 2 * s.w).sum(); n2 = ((s.T - s.x) * abs(s.eT) ** 2 * s.w).sum(); return r1, r2, r3, n1, n2
    def stat(s, U):
        m = (s.d * abs(U) ** 2).max(1); return m.mean(), m.max()
def panels(T, k, grade=1.5, smallest=None):
    """k uniform panels on (0,T), refined geometrically towards both ends"""
    b = np.linspace(0, T, k + 1); s = smallest or T / k / 30; left = []; h = T / k
    while h > s: h /= grade; left.append(h)
    return np.unique(np.concatenate([b, left, T - np.array(left)]))
