# Curated by Paata Ivanisvili
"""Independent check of Theorem 3 for ATOMIC measures (M is then discontinuous), exact derivatives, dimension n = 1..6.

mu = sum_j (1-|a_j|^2) A_j delta_{a_j};  M(z) = (1-|z|^2)^{-3} mu(D_{7/8}(z));  E(f) = ||f||^2 - lam int (Mf,f)(1-|w|^2) dA.
K_kl = coefficient blocks of the reproducing kernel = inverse of the Gram matrix of E on polynomials of degree < N;
Q = ((1-|z|^2) K(z,z))^{-1};  R_Q = d dbar Q - (dbar Q) Q^{-1} (d Q).  Claim: R_Q >= (3 lam/160) m_mu, 1/2 <= Q <= 1.
The integral over the disc {rho(w,a_j) < 7/8} is computed exactly in the moments: the weight of the atom j is
(1-|w|^2)^{-2} 1_{D_{7/8}(a_j)}(w) dA(w) = d lambda on a hyperbolic disc, pulled back to |zeta| < 7/8 (Gauss--Legendre x trapezoid)."""
import numpy as np
rng = np.random.default_rng(5)


def moments(a, N, R=7 / 8, nr=60, nt=512):
    x, w = np.polynomial.legendre.leggauss(nr)
    r = R * (x + 1) / 2
    wr = w * R / 2
    th = 2 * np.pi * np.arange(nt) / nt
    rr, tt = np.meshgrid(r, th, indexing='ij')
    zeta = rr * np.exp(1j * tt)
    W = (wr[:, None] * 2 * rr / nt) / (1 - rr ** 2) ** 2
    z = ((a + zeta) / (1 + np.conj(a) * zeta)).ravel()
    V = np.vander(z, N, increasing=True)
    return (V.T * W.ravel()) @ V.conj()          # [k,l] = int z^k conj(z)^l d lambda over D_{7/8}(a)


def experiment(n, J, N, rmax):
    a = np.sqrt(rng.uniform(0, rmax ** 2, J)) * np.exp(2j * np.pi * rng.uniform(size=J))
    A = []
    for _ in range(J):
        v = rng.normal(size=n) + 1j * rng.normal(size=n)
        A.append(np.outer(v, v.conj()) / np.linalg.norm(v) ** 2)
    G1 = np.zeros((N * n, N * n), complex)       # quadratic form int (Mf,f)(1-|w|^2)dA in the coefficients, index (k,alpha)
    for aj, Aj in zip(a, A):
        # f = sum z^k x_k: sum_{k,l} mom[k,l] (A x_k, x_l) = sum conj(x_l)_a A_ab (x_k)_b mom[k,l]
        G1 += (1 - abs(aj) ** 2) * np.kron(moments(aj, N).T, Aj)
    G1 = (G1 + G1.conj().T) / 2
    c = np.linalg.eigvalsh(G1)[-1]
    lam = 1 / (2 * c)
    Kinv = np.linalg.inv(np.eye(N * n) - lam * G1)
    k = np.arange(N)

    def ev(z):
        p = z ** k
        dp = np.where(k > 0, k * z ** np.maximum(k - 1, 0), 0)
        E0, E1 = np.kron(p[None, :], np.eye(n)), np.kron(dp[None, :], np.eye(n))
        K = E0 @ Kinv @ E0.conj().T
        dK = E1 @ Kinv @ E0.conj().T
        ddK = E1 @ Kinv @ E1.conj().T
        s = 1 - abs(z) ** 2                        # F = s K,  Q = F^{-1}
        F = s * K
        dF = s * dK - np.conj(z) * K
        dbF = dF.conj().T
        ddF = s * ddK - z * dK - np.conj(z) * dK.conj().T - K
        Q = np.linalg.inv(F)
        # R_Q = -Q [ddF - dF Q dbF] Q
        return Q, -Q @ (ddF - dF @ Q @ dbF) @ Q
    worst, qmin, qmax, tail = np.inf, np.inf, 0, 0
    pts = np.concatenate([a * (1 - 1e-9), np.sqrt(rng.uniform(0, rmax ** 2, 300)) * np.exp(2j * np.pi * rng.uniform(size=300))])
    for z in pts:
        Q, R = ev(z)
        m = sum(((1 - abs(aj) ** 2) * Aj for aj, Aj in zip(a, A) if abs((z - aj) / (1 - np.conj(aj) * z)) < .5), np.zeros((n, n), complex)) / (1 - abs(z) ** 2) ** 3
        q = np.linalg.eigvalsh(Q)
        qmin, qmax = min(qmin, q[0]), max(qmax, q[-1])
        tail = max(tail, abs(z) ** (2 * N) * N ** 2)
        D = (R + R.conj().T) / 2 - (3 * lam / 160) * m
        worst = min(worst, np.linalg.eigvalsh(D)[0] * (1 - abs(z) ** 2) ** 2)
    return c, lam, qmin, qmax, worst, tail


print(" n  J   emb.const(M)   lam      min Q    max Q   min eig (1-|z|^2)^2 [R_Q - (3 lam/160) m_mu]   truncation")
for (n, J, N, rmax) in [(1, 3, 60, .6), (2, 4, 70, .7), (3, 8, 70, .7), (4, 12, 60, .7), (6, 16, 50, .6)]:
    c, lam, q0, q1, w, t = experiment(n, J, N, rmax)
    print(f"{n:2d} {J:2d}   {c:10.3f}   {lam:.2e}  {q0:.4f}  {q1:.4f}   {w: .3e}    {t:.0e}")
