# Remark 4: U2 = W U1 W*, W = Cayley transform of tA, A = [[0,X],[X*,0]]: finite rank difference, X = I version.
# Finite-dimensional algebra check on random data (rank count and the telescoping identity).
import numpy as np
rng = np.random.default_rng(1)
n = 40
z = np.exp(1j * np.sort(rng.uniform(0, 2 * np.pi, n)))
U = np.diag(z)
u, v = rng.normal(size=(n, 3)) + 0j, rng.normal(size=(n, 3)) + 0j
v[:, 2] = -(u[:, 0] * v[:, 0] + u[:, 1] * v[:, 1]) / u[:, 2]      # sum u_k v_k = 0
x = (u @ v.T) / (z[:, None] - z[None, :] + np.eye(n)); np.fill_diagonal(x, 0)
X = x.T                                                            # X[out,in]
print("rank [X,U] =", np.linalg.matrix_rank(X @ U - U @ X, tol=1e-9))
O = np.zeros((n, n)); A = np.block([[O, X], [X.conj().T, O]]); V1 = np.block([[U, O], [O, U]])
t = 0.1; I = np.eye(2 * n)
W = (I + 1j * t * A) @ np.linalg.inv(I - 1j * t * A)
V2 = W @ V1 @ W.conj().T
print("unitarity", np.linalg.norm(V2 @ V2.conj().T - I), " rank(V2-V1) =", np.linalg.matrix_rank(V2 - V1, tol=1e-9))
