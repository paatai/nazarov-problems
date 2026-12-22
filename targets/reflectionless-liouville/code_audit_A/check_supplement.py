"""Evidence only. Checks for the supplement of the audit.
(1) (U'): for f = theta_r/m_r - theta_R/m_R the pairing equals  int (v-v(x0)) g_{r,R} dmu + O(1), uniformly in r, R.
    Test on graphs over R^1 (n=s=1) and R^1-weights, in the plane: flat line, V-shape, half line, periodic graph.
(2) identities  A + 2G = B  for both truncations (algebra) with random data, unbounded v.
(3) Faber-Krahn inequality on a discretised 1-regular set.
"""
import numpy as np
rng = np.random.default_rng(0)

def cut(t, r):  # 1 on |t|<=r, 0 for |t|>=2r
    return np.clip(2 - t / r, 0, 1)

def pairing(X, m, e, x0, r, R):
    s = 1.0
    v = X @ e
    rad = np.linalg.norm(X - x0, axis=1)
    th_r, th_R = cut(rad, r), cut(rad, R)
    mr, mR = (th_r * m).sum(), (th_R * m).sum()
    f = th_r / mr - th_R / mR
    psi = cut(rad, 4 * R); chi = cut(rad, 4 * r)
    N = len(X); P = 0.0; G = 0.0
    B = 2000
    idx = np.arange(N)
    for a in range(0, N, B):
        ii = idx[a:a + B]
        D = np.sqrt(((X[ii, None, :] - X[None, :, :]) ** 2).sum(2))
        D[D == 0] = np.inf
        J = D ** (-s - 1)
        dv = v[ii, None] - v[None]
        MM = m[ii, None] * m[None]
        P += (J * dv * 0.5 * (f[None] * psi[ii, None] - psi[None] * f[ii, None]) * MM).sum()
        P += (((J * dv * f[None] * m[None]).sum(1)) * (1 - psi[ii]) * m[ii]).sum()
        G += (J * (v[ii, None] - x0 @ e) * th_r[None] / mr * (psi - chi)[ii, None] * MM).sum()
    return P, G

L = 130.0; h = 0.05
t = np.arange(-L, L, h) + h / 2
e = np.array([0.0, 1.0])
def graph(u, du):
    return np.c_[t, u], h * np.sqrt(1 + du ** 2)
cases = {
    'flat line': (graph(0 * t, 0 * t), np.array([h / 2, 0.0])),
    'V-shape |t|': (graph(np.abs(t), np.sign(t)), np.array([h / 2, h / 2])),
    'periodic': (graph(np.sin(t), np.cos(t)), np.array([h / 2, np.sin(h / 2)])),
}
for name, ((X, m), x0) in cases.items():
    for (r, R) in [(1, 2), (1, 4), (1, 8), (1, 16), (2, 16), (0.5, 16)]:
        P, G = pairing(X, m, e, x0, r, R)
        print(f"{name:12s} r={r:4} R={R:3}  P={P:8.3f}  main={G:8.3f}  diff={P-G:7.3f}")
# half line in R^1 (hole): direction along the line
X = np.c_[t[t > 0], 0 * t[t > 0]]; m = np.full(len(X), h)
for (r, R) in [(0.5, 16), (1, 16), (2, 16), (4, 16), (8, 16)]:
    P, G = pairing(X, m, np.array([1.0, 0.0]), np.array([h / 2, 0.0]), r, R)
    print(f"half line    r={r:4} R={R:3}  P={P:8.3f}  main={G:8.3f}  diff={P-G:7.3f}")

# (2)
for K in (0.3, 1.0, 3.0):
    N = 200; v = np.abs(rng.normal(size=N)) * 3; th = rng.uniform(0, 1, N)
    w = np.maximum(v - K, 0); z = np.maximum(K - v, 0)
    lhs = (v[:, None] - v[None]) * ((w * th**2)[:, None] - (w * th**2)[None])
    A = ((w * th)[:, None] - (w * th)[None]) ** 2
    BB = w[:, None] * w[None] * (th[:, None] - th[None]) ** 2
    GG = z[:, None] * (w * th**2)[None] + z[None] * (w * th**2)[:, None]
    print("upper truncation identity error", np.abs(lhs - (A - BB + GG)).max())
# (3) Faber-Krahn on the periodic graph: int g^2 <= C mu(A)^{1/s} double int (g(x)-g(y))^2 J
(X, m), _ = cases['periodic']
sel = np.abs(X[:, 0]) < 60; X = X[sel]; m = m[sel]
D = np.sqrt(((X[:, None] - X[None]) ** 2).sum(2)); D[D == 0] = np.inf; J = D ** -2.0
best = 0
for _ in range(60):
    c = rng.uniform(-20, 20, 3); wd = rng.uniform(0.2, 6, 3)
    g = sum(rng.normal() * np.maximum(1 - np.abs(X[:, 0] - ci) / wi, 0) for ci, wi in zip(c, wd))
    EE = (((g[:, None] - g[None]) ** 2) * J * m[:, None] * m[None]).sum()
    muA = m[g != 0].sum()
    best = max(best, (g**2 * m).sum() / (muA * EE))
print("Faber-Krahn ratio (bounded):", best)
