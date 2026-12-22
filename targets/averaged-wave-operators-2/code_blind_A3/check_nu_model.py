"""Evidence only. Checks of the formulas of Section 6 (level 2, second model) on a discrete measure mu:
V = (1 - 2 1(x)1) U on L^2(mu), nu = spectral measure of (V, 1), Phi: L^2(nu) -> L^2(mu), Phi(e^{inw}) = V^n 1.
1. G_mu G_nu = 1 for the Herglotz functions.
2. psi_n = Phi* e^{inx}: psi_n(w) = e^{inw}(1 + 2 sum_{k=1}^n m_k e^{-ikw}), m_k = int e^{ikx} dmu, and for -n.
3. For X = Phi T Phi*, T with kernel i beta(z) alpha(w)/(1 - e^{i(z-w)}) on L^2(nu), alpha, beta >= 0 with
   disjoint supports: rank [X,U] <= 3 and
   -Im (D_N(X)1,1) = (1/N) iint beta(z) alpha(w) [2(|P_N|^2 + |P_{N+1}|^2) - 1/2] dnu dnu,
   |P_n(z,w)|^2 = |psi_n(z) - psi_n(w)|^2 / (4 |e^{iz} - e^{iw}|^2).
"""
import numpy as np

rng = np.random.default_rng(5)
n = 24
x = np.sort(rng.uniform(0, 2 * np.pi, n))
mw = rng.uniform(0.5, 1.5, n)
mw /= mw.sum()
one = np.sqrt(mw)                       # coordinates of the function 1 in the basis delta_k/sqrt(w_k)
U = np.diag(np.exp(1j * x))
R = np.eye(n) - 2 * np.outer(one, one)
V = R @ U
ev, vec = np.linalg.eig(V)
# V is unitary (normal), eigenvectors orthonormal after normalisation (distinct eigenvalues)
vec = vec / np.linalg.norm(vec, axis=0)
Q, _ = np.linalg.qr(vec)                # safety for close eigenvalues
c = vec.conj().T @ one                  # components of 1
w = np.angle(ev)
nw = np.abs(c) ** 2                     # nu({w_j})
phase = c / np.abs(c)
Phi = vec * phase                       # columns = Phi(delta_{w_j}/sqrt(nu_j)); Phi* 1 = sqrt(nu)
print("orthonormality of eigenbasis:", np.abs(vec.conj().T @ vec - np.eye(n)).max())

z0 = 0.7 * np.exp(0.3j)
G_mu = np.sum(mw * (np.exp(1j * x) + z0) / (np.exp(1j * x) - z0))
G_nu = np.sum(nw * (np.exp(1j * w) + z0) / (np.exp(1j * w) - z0))
print("1. |G_mu G_nu - 1| =", abs(G_mu * G_nu - 1))


def m(k):
    return np.sum(mw * np.exp(1j * k * x))


def psi(j):
    if j >= 0:
        return np.exp(1j * j * w) * (1 + 2 * sum(m(k) * np.exp(-1j * k * w) for k in range(1, j + 1)))
    n_ = -j
    return -np.exp(-1j * n_ * w) * np.conj(1 + 2 * sum(m(k) * np.exp(-1j * k * w) for k in range(1, n_)))


err2 = 0.0
for j in range(-6, 7):
    direct = (Phi.conj().T @ (np.exp(1j * j * x) * one)) / np.sqrt(nw)   # Phi* e^{ijx} as function on nu-atoms
    err2 = max(err2, np.abs(direct - psi(j)).max())
print("2. max |psi_n - formula| =", err2)

beta = np.where(np.arange(n) % 3 == 0, rng.uniform(0.2, 1, n), 0.0)
alpha = np.where(np.arange(n) % 3 == 1, rng.uniform(0.2, 1, n), 0.0)
Zz, Ww = np.meshgrid(w, w, indexing="ij")
with np.errstate(divide="ignore", invalid="ignore"):
    K = 1j * beta[:, None] * alpha[None, :] / (1 - np.exp(1j * (Zz - Ww)))
K[~np.isfinite(K)] = 0
Tm = np.sqrt(nw)[:, None] * K * np.sqrt(nw)[None, :]
X = Phi @ Tm @ Phi.conj().T
print("   rank of [X,U]:", np.linalg.matrix_rank(X @ U - U @ X, tol=1e-9))


def D(N, X):
    out = np.zeros_like(X)
    for k in range(1, N + 1):
        Uk = np.diag(np.exp(1j * k * x))
        out += Uk @ X @ Uk.conj().T - Uk.conj().T @ X @ Uk
    return out / N


def P2(k):
    p = psi(k)
    with np.errstate(divide="ignore", invalid="ignore"):
        q = np.abs(p[:, None] - p[None, :]) ** 2 / (4 * np.abs(np.exp(1j * Zz) - np.exp(1j * Ww)) ** 2)
    q[~np.isfinite(q)] = 0
    return q


for N in (1, 3, 8, 20):
    lhs = -np.imag(one.conj() @ D(N, X) @ one)
    rhs = np.sum(beta[:, None] * alpha[None, :] * (2 * (P2(N) + P2(N + 1)) - 0.5) * nw[:, None] * nw[None, :]) / N
    print(f"3. N={N}: -Im(D_N(X)1,1) = {lhs:.10f}, formula = {rhs:.10f}, diff = {abs(lhs - rhs):.2e}")
