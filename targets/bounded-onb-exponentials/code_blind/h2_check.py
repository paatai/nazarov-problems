"""Evidence only, H2: triangle weight w0 on 3I (apex 2/3 at 1/2), gaps >= gamma0 = pi*sqrt(32/27).
G[k,j] = <e_{xi_j}, e_{xi_k}>_{w0} = w0hat(xi_k - xi_j), w0hat(z) = e^{-iz/2} (sin(3z/4)/(3z/4))^2.
Checks eps = ||G - I||_{1->1} <= 1/2 and the final constant max(sqrt(M/m), sup_I|u| (Mm)^{1/4}) <= sqrt(3/2)."""
import numpy as np

rng = np.random.default_rng(1)
g0 = np.pi * np.sqrt(32 / 27)
M, m = 2 / 3, 4 / 9
xI = np.linspace(0, 1, 2001)


def w0hat(z):
    s = np.sinc(3 * z / (4 * np.pi))       # numpy sinc(x) = sin(pi x)/(pi x)
    return np.exp(-1j * z / 2) * s ** 2


worst_eps, worst_C = 0, 0
for trial in range(300):
    N = rng.integers(2, 120)
    gaps = g0 * (1 + (rng.exponential(0.3, N - 1) if trial % 2 else np.zeros(N - 1)))
    xi = np.concatenate([[0], np.cumsum(gaps)])
    G = w0hat(xi[:, None] - xi[None, :])
    eps = np.max(np.sum(np.abs(G - np.eye(N)), axis=0))
    ev, V = np.linalg.eigh(G)
    A = V @ np.diag(ev ** -0.5) @ V.conj().T
    U = A.T @ np.exp(1j * np.outer(xi, xI))
    C = max(np.sqrt(M / m), np.max(np.abs(U)) * (M * m) ** 0.25)
    worst_eps, worst_C = max(worst_eps, eps), max(worst_C, C)
print(f"gamma0 = {g0:.4f}; worst eps = {worst_eps:.4f} (bound 1/2); worst C = {worst_C:.5f} (claim sqrt(3/2) = "
      f"{np.sqrt(1.5):.5f}); sup term alone <= sqrt2*(8/27)^(1/4) = {np.sqrt(2) * (8 / 27) ** 0.25:.4f}")
