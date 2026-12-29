# Curated by Paata Ivanisvili
"""Independent check of the examples E1, E5, E6, E7 of examples.py with explicit matrices.

mu is replaced by its atomic approximation with 2^L equal atoms; U, V, V1, V2 are explicit unitary
matrices, S_n is computed by powers, and its norm is compared with rho(T_n(M_A) T_n(M_B)), where the
moments come from the Fourier coefficients of mu and from the inversion of the Herglotz function.
"""
from itertools import product
import numpy as np
from scipy.linalg import eigh, toeplitz

L, NMAX = 6, 40


def H(a):
    return a.conj().T


def nrm(a):
    return np.linalg.norm(a, 2)


def S(U1, U2, K, n):
    """sum_{k<n} U2^{-k-1} K U1^k (Horner's scheme)"""
    out = np.zeros_like(K)
    for _ in range(n):
        out = H(U2) @ (K + out @ U1)
    return out


x = np.array(sorted(2 * sum(w * 3.0 ** (-i - 1) for i, w in enumerate(ws)) for ws in product((0, 1), repeat=L)))
z = np.exp(1j * x)
N = len(z)
e = np.full(N, N ** -0.5, complex)              # the function 1 in the orthonormal basis of L^2(mu)
U = np.diag(z)
V = U - 2 * np.outer(e, (np.conj(z) * e).conj())
assert nrm(V @ H(V) - np.eye(N)) < 1e-12
c = np.array([np.mean(z ** q) for q in range(NMAX + 2)])


def bt(cc, n):
    r = cc.shape[1]
    T = np.zeros((n * r, n * r), complex)
    for i in range(r):
        for j in range(r):
            T[i::r, j::r] = toeplitz(cc[:n, i, j], cc[:n, j, i].conj())
    return T


def rho(ca, cb, n):
    w, Q = eigh(bt(ca, n))
    Lw = Q * np.sqrt(np.clip(w, 0, None))
    return eigh(H(Lw) @ bt(cb, n) @ Lw, eigvals_only=True)[-1]


def dual(cc):
    r = cc.shape[1]
    cs = np.conj(np.transpose(cc, (0, 2, 1)))
    d = np.zeros_like(cs)
    d[0] = np.eye(r)
    for q in range(1, len(cs)):
        d[q] = -cs[q] - 2 * sum((cs[j] @ d[q - j] for j in range(1, q)), np.zeros((r, r)))
    return np.conj(np.transpose(d, (0, 2, 1)))


def compare(name, U1, U2, K, ca, cb):
    err = max(abs(nrm(S(U1, U2, K, n)) ** 2 - rho(ca, cb, n)) / rho(ca, cb, n) for n in range(1, NMAX, 3))
    print(f'  {name:46s} relative error {err:.1e}')


c1 = c[:, None, None]
nu = dual(c1)
print('moments of nu from 1/F against (V^q 1, 1):',
      f'{max(abs(nu[q, 0, 0] - e.conj() @ np.linalg.matrix_power(V, q) @ e) for q in range(NMAX)):.1e}')
compare('E1: X = I, K = U - V = 2(., zbar)1', U, V, U - V, 4 * c1, nu)
compare('E3: K = (., 1)1 on L^2(mu)', U, U, np.outer(e, e.conj()), c1, c1)


def mom2(s):
    q = np.arange(NMAX + 1)
    M = np.zeros((NMAX + 1, 2, 2), complex)
    M[:, 0, 0] = M[:, 1, 1] = c[q]
    M[:, 0, 1] = s * np.concatenate([[np.conj(c[1])], c[:NMAX]])
    M[:, 1, 0] = s * c[q + 1]
    return M


K5 = V @ U - U @ V
K5b = 2 * np.outer(z * e, (np.conj(z) * e).conj()) - 2 * np.outer(e, (np.conj(z) ** 2 * e).conj())
assert nrm(K5 - K5b) < 1e-12
compare('E5: X = V, K = 2(., zbar)z - 2(., zbar^2)1', U, U, K5, mom2(1), 4 * mom2(-1))
compare('E6: K = 2(., zbar)z + 2(., zbar^2)1', U, U,
        2 * np.outer(z * e, (np.conj(z) * e).conj()) + 2 * np.outer(e, (np.conj(z) ** 2 * e).conj()),
        mom2(1), 4 * mom2(1))

ang = np.array([0.0, 2 * np.pi / 3, 4 * np.pi / 3])
vec = np.sqrt(2 / 3) * np.stack([np.cos(ang / 2 + 0.2), np.exp(1j * ang) * np.sin(ang / 2 + 0.2)], axis=1)
W0 = sum(np.outer(v, v.conj()) for v in vec)
vec = vec @ np.linalg.inv(np.linalg.cholesky(W0)).T
z1 = np.concatenate([z, np.exp(0.4j) * z, [np.exp(0.9j)]])
a = np.concatenate([np.outer(np.full(N, N ** -0.5), vec[0].conj()), np.outer(np.full(N, N ** -0.5), vec[1].conj()),
                    vec[2].conj()[None, :]])     # rows: the constants c -> (c, v_i) on each scalar component
V1 = np.diag(z1)
assert nrm(H(a) @ a - np.eye(2)) < 1e-12
V2 = V1 @ (np.eye(len(z1)) - 2 * a @ H(a))
SIG = np.array([H(a) @ np.diag(z1 ** q) @ a for q in range(NMAX + 1)])
D = dual(SIG)
print('moments of Sigma\'/4 from F^{-1} against a* V2^q a:',
      f'{max(nrm(D[q] - H(a) @ np.linalg.matrix_power(V2, q) @ a) for q in range(NMAX)):.1e}')
compare('E7: X = I, K = V1 - V2 = 2 V1 a a*', V1, V2, V1 - V2, SIG, 4 * D)
