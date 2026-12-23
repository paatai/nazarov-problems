# Curated by Paata Ivanisvili
# Check of Lemma 3.3 (m=2): u = random sum of plane waves (not a polynomial), phi = (4 rho^2-|x|^2) u, X0 = all solutions of grad phi = xi in |x|<2 rho.
# L_x(z) = det int_0^1 D^2 phi(x+s(z-x)) ds / det D^2 phi(x) must be delta on X0.  Second part: evaluations at X0 on polynomials of degree <= t.
import numpy as np
rng = np.random.default_rng(7)
rho = 3.0; NW = 40
th = rng.uniform(0, 2 * np.pi, NW); K = np.c_[np.cos(th), np.sin(th)] * rng.uniform(.3, 1.6, NW)[:, None]; a, b = rng.normal(size=(2, NW))
def jet(x):
    p = x @ K.T; c, s = np.cos(p), np.sin(p); u = c @ a + s @ b; g = (-s * a + c * b) @ K; h = -(c * a + s * b)
    H = np.einsum('ni,ij,ik->njk', h, K, K); chi = 4 * rho**2 - (x**2).sum(1); gc = -2 * x
    G = chi[:, None] * g + u[:, None] * gc
    HH = chi[:, None, None] * H + np.einsum('nj,nk->njk', g, gc) + np.einsum('nj,nk->njk', gc, g) - 2 * u[:, None, None] * np.eye(2)
    return u, G, HH
xi = np.array([1e-3, -2e-3])
g1 = np.arange(-2 * rho, 2 * rho, .15); y = np.stack(np.meshgrid(g1, g1), -1).reshape(-1, 2); y = y[np.hypot(*y.T) < 2 * rho]
for _ in range(60):
    u, G, H = jet(y); st = np.linalg.solve(H + 1e-14 * np.eye(2), (G - xi)[:, :, None])[:, :, 0]
    n = np.hypot(*st.T); y = y - st * np.minimum(1, .2 / np.maximum(n, 1e-30))[:, None]
u, G, H = jet(y); ok = (np.hypot(*(G - xi).T) < 1e-9) & (np.hypot(*y.T) < 2 * rho); y = y[ok]; X = []
for p in y:
    if all(np.hypot(*(p - q)) > 1e-6 for q in X): X.append(p)
X = np.array(X); u, G, H = jet(X); n = len(X)
s, w = np.polynomial.legendre.leggauss(60); s = (s + 1) / 2; w = w / 2
M = np.zeros((n, n))
for i in range(n):
    for j in range(n):
        A = (w[:, None, None] * jet(X[i] + s[:, None] * (X[j] - X[i]))[2]).sum(0); M[i, j] = np.linalg.det(A) / np.linalg.det(H[i])
print(f'solutions of grad phi = xi: {n}; max |L_x(x\')-delta| = {np.abs(M-np.eye(n)).max():.2e}; |det D^2 phi| from {np.abs(np.linalg.det(H)).min():.2e} to {np.abs(np.linalg.det(H)).max():.2e}')
