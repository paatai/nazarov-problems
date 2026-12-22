"""Evidence only. Checks on a discrete model (mu = sum of point masses, L^2(mu) = C^n):
1. Identity 5.2: D_N(X) = -Phi_N o (X - U X U^{-1}), Phi_N(t) = e^{-it/2} sin(Nt/2) sin((N+1)t/2) / (N sin^2(t/2)).
2. For S = P_0 U and a polynomial p: [p(S), U] has the kernel e^{iy}(v(x) - v(y)) with v = p(S)1 (formula 5.1).
"""
import numpy as np

rng = np.random.default_rng(3)
n = 40
x = np.sort(rng.uniform(0, 2 * np.pi, n))
w = rng.uniform(0.5, 1.5, n)
w /= w.sum()
# L^2(mu) with weights w; work in the orthonormal basis e_k = delta_k / sqrt(w_k)
U = np.diag(np.exp(1j * x))
X = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))


def D(N, X):
    out = np.zeros_like(X)
    for m in range(1, N + 1):
        Um = np.linalg.matrix_power(U, m)
        out += Um @ X @ Um.conj().T - Um.conj().T @ X @ Um
    return out / N


def Phi(N, t):
    t = np.where(np.abs(np.sin(t / 2)) < 1e-14, 1e-9, t)
    return np.exp(-1j * t / 2) * np.sin(N * t / 2) * np.sin((N + 1) * t / 2) / (N * np.sin(t / 2) ** 2)


T = x[:, None] - x[None, :]
err1 = 0.0
for N in (1, 2, 7, 30):
    C = X - U @ X @ U.conj().T
    err1 = max(err1, np.abs(D(N, X) + Phi(N, T) * C).max() / np.abs(D(N, X)).max())
print("1. identity 5.2, max relative error:", err1)

# S = P_0 U, P_0 = 1 - 1 (x) 1 ; the constant function 1 has coordinates sqrt(w_k)
one = np.sqrt(w)
P0 = np.eye(n) - np.outer(one, one.conj())
S = P0 @ U
coef = rng.standard_normal(6) + 1j * rng.standard_normal(6)
pS = sum(c * np.linalg.matrix_power(S, k) for k, c in enumerate(coef))
comm = pS @ U - U @ pS
v = (pS @ one) / np.sqrt(w)          # the function v = p(S)1 as values at the atoms
# an operator with kernel k(x,y) w.r.t. mu has matrix sqrt(w_x) k(x,y) sqrt(w_y) in the basis e_k
kern = np.exp(1j * x)[None, :] * (v[:, None] - v[None, :])
mat = np.sqrt(w)[:, None] * kern * np.sqrt(w)[None, :]
print("2. formula 5.1, max error:", np.abs(comm - mat).max(), " rank of [p(S),U]:",
      np.linalg.matrix_rank(comm, tol=1e-9))
