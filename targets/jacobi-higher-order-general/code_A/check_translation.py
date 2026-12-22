# Curated by Paata Ivanisvili
# Checks (evidence): (a) for A = m T_m^4 U_m^2 the sum rule functional of J,
#   F(J) = sum tr[Phi_A(J)-Phi_A(J_0)] - a_0 sum log p_n (Phi_A' = polynomial part of A(z) sqrt(z^2-4)),
# equals the x^4 functional of the block Jacobi matrix T_m(J); (b) the local gauge-covariant matrices
#   S_i, X_i, Y_i, Z_i of the natural blocks (A_i lower triangular) have the same traces as the
#   type 1 quantities after the gauge transformation O_{i+1} = V_i^T O_i.
import numpy as np
from numpy.polynomial import polynomial as P, chebyshev as Ch
from math import comb
rng = np.random.default_rng(0)
def T_poly(m):                                  # T_m(2cos f) = 2cos mf, as a polynomial in x
    c = np.zeros(m + 1); c[m] = 1; q = Ch.cheb2poly(c)           # classical T_m(x/2)
    return 2 * np.array([q[k] / 2 ** k for k in range(len(q))])
def U_poly(m):                                  # U_m(2cos f) = sin mf / sin f
    a, b = np.array([1.0]), np.array([0.0, 1.0])
    if m == 1: return a
    for _ in range(m - 2): a, b = b, P.polysub(P.polymul([0, 1], b), a)
    return b
def phi_and_a0(A):                              # A(z) sqrt(z^2-4) = Phi'(z) - a0/z - ...
    d = len(A) - 1; K = d + 3
    s = np.zeros(2 * K + 2)                     # z^{j}: index j+K, coefficients of z sqrt(1-4/z^2)
    bk = 1.0
    for k in range(K + 1):
        if 1 - 2 * k + K >= 0: s[1 - 2 * k + K] = bk
        bk *= (0.5 - k) / (k + 1) * (-4)
    prod = np.convolve(A, s)                    # index = power + K
    dphi = prod[K:]; return np.concatenate([[0.0], dphi / np.arange(1, len(dphi) + 1)]), -prod[K - 1]
def matpoly(c, J):
    R = np.zeros_like(J)
    for a in reversed(c): R = R @ J + a * np.eye(len(J))
    return R
def sqrtm(S): w, V = np.linalg.eigh(S); return (V * np.sqrt(w)) @ V.T
for m in (1, 2, 3):
    A = m * P.polymul(P.polypow(T_poly(m), 4), P.polypow(U_poly(m), 2)); phi, a0 = phi_and_a0(A)
    L, pad = 18, 12 * m; N = L + 2 * pad; p = np.ones(N); q = np.zeros(N)
    p[pad:pad + L] += 0.15 * rng.uniform(-1, 1, L); q[pad:pad + L] = 0.15 * rng.uniform(-1, 1, L)
    J = np.diag(q) + np.diag(p[1:], 1) + np.diag(p[1:], -1); J0 = np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)
    F = np.trace(matpoly(phi, J) - matpoly(phi, J0)) - a0 * np.sum(np.log(p))
    Tm = T_poly(m); G, G0 = matpoly(Tm, J), matpoly(Tm, J0)
    Phi = lambda g: np.linalg.matrix_power(g, 6) / 6 - np.linalg.matrix_power(g, 4) / 2 - g @ g
    F4 = np.trace(Phi(G) - Phi(G0)) - 4 * sum(np.log(G[n, n + m]) for n in range(N - m))
    print(f"m={m}: a0={a0:.10f} (expected {4 * m}), F(J)={F:.12f}, x^4 functional of T_m(J)={F4:.12f}")
    nb = N // m; bl = lambda i, j: G[i * m:(i + 1) * m, j * m:(j + 1) * m]
    r = range(2, nb - 3); A_, B_ = {i: bl(i, i + 1) for i in range(nb - 1)}, {i: bl(i, i) for i in range(nb)}
    lo = {i: sqrtm(A_[i] @ A_[i].T) for i in A_}; ro = {i: sqrtm(A_[i].T @ A_[i]) for i in A_}
    V = {i: np.linalg.solve(lo[i], A_[i]) for i in A_}; I = np.eye(m)
    mu = {i: (-1) ** (i + 1) * (B_[i] @ A_[i] + A_[i] @ B_[i + 1]) for i in range(nb - 1)}
    k = {i: 2 * I - A_[i - 1].T @ A_[i - 1] - A_[i] @ A_[i].T - B_[i] @ B_[i] for i in range(1, nb - 1)}
    Hh = {i: ro[i] @ lo[i + 1] + lo[i + 1] @ ro[i] - 2 * I for i in range(nb - 2)}
    S = {i: (ro[i - 1] - lo[i]) @ (ro[i - 1] - lo[i]) + B_[i] @ B_[i] for i in r}
    X = {i: k[i] - 0.5 * V[i] @ Hh[i] @ V[i].T - 0.5 * V[i - 1].T @ Hh[i - 2] @ V[i - 1] for i in r}
    Y = {i: 0.5 * V[i] @ Hh[i] @ V[i].T - 0.5 * V[i - 1].T @ Hh[i - 2] @ V[i - 1] for i in r}
    Z = {i: V[i] @ V[i + 1] @ mu[i + 1].T - mu[i] for i in r}
    loc = [sum(np.trace(S[i] @ S[i] @ S[i]) for i in r), sum(np.sum(X[i] ** 2) + np.sum(Y[i] ** 2) + np.sum(Z[i] ** 2) for i in r)]
    O = {0: I}
    for i in range(nb - 1): O[i + 1] = V[i].T @ O[i]
    A1 = {i: O[i].T @ A_[i] @ O[i + 1] for i in A_}; B1 = {i: O[i].T @ B_[i] @ O[i] for i in B_}
    sy = max(np.abs(A1[i] - A1[i].T).max() for i in A1)
    k1 = {i: 2 * I - A1[i - 1] @ A1[i - 1] - A1[i] @ A1[i] - B1[i] @ B1[i] for i in range(1, nb - 1)}
    H1 = {i: A1[i] @ A1[i + 1] + A1[i + 1] @ A1[i] - 2 * I for i in range(nb - 2)}
    m1 = {i: (-1) ** (i + 1) * (B1[i] @ A1[i] + A1[i] @ B1[i + 1]) for i in range(nb - 1)}
    S1 = {i: (A1[i - 1] - A1[i]) @ (A1[i - 1] - A1[i]) + B1[i] @ B1[i] for i in r}
    M1 = sum(np.sum((k1[i] - 0.5 * (H1[i] + H1[i - 2])) ** 2) + np.sum((0.5 * (H1[i] - H1[i - 2])) ** 2) + np.sum((m1[i + 1].T - m1[i]) ** 2) for i in r)
    t1 = [sum(np.trace(S1[i] @ S1[i] @ S1[i]) for i in r), M1]
    print(f"      symmetric after gauge: {sy:.1e}; (sum tr S^3, M): local {loc}, type 1 {t1}, ratio 2F/(M+S3) = {2 * F / sum(t1):.4f}")
