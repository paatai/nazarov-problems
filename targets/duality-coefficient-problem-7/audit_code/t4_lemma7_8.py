# Curated by Paata Ivanisvili
# (1) Lemma 7 for linear systems du = T diag(chi^{1/2}) dB, T_ii = 1, P_ij = T_ij^2/M: compares E int chi_k dt with 80 S_k and with S_k.
# (2) End-to-end run of section 4.14 for K = conv{+-v^i}: weights b by iteration of the map of Lemma 8, then the diffusion; are all inequalities |z_j + x_j(F)| >= 2a_j solved?
import sys
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
eta = lambda y: np.minimum(1, np.maximum(2 - np.abs(y), 0))
def run(T, u0, paths=1500, dt=.004, tmax=400.):
    m = len(T); u = np.tile(u0, (paths, 1)); occ = np.zeros((paths, m)); X = np.zeros((paths, m)); t = 0
    while t < tmax:
        e = eta(u); act = e.max() > 1e-3
        if not act: break
        dB = rng.normal(size=(paths, m)) * np.sqrt(dt); dX = e * dB; X += dX; u += dX @ T.T; occ += e ** 2 * dt; t += dt
    return occ, u, X
print('part 1: Lemma 7')
for m, kind in [(5, 'gauss'), (10, 'gauss'), (10, 'signs'), (12, 'triang'), (10, 'sparse')]:
    if kind == 'gauss': T = rng.normal(size=(m, m)) * .7
    if kind == 'signs': T = rng.choice([-1., 1.], size=(m, m))
    if kind == 'triang': T = np.tril(np.ones((m, m))) * rng.choice([-1., 1.], size=(m, m))
    if kind == 'sparse': T = rng.normal(size=(m, m)) * (rng.random((m, m)) < .2) * 3
    np.fill_diagonal(T, 1.); W = T ** 2; M = max(1., 4 * np.abs(np.linalg.eigvals(W)).max()); P = W / M
    S = M * np.linalg.solve(np.eye(m) - 2 * P, np.ones(m)); assert S.min() > 0
    occ, u, X = run(T, rng.uniform(-1.5, 1.5, m))
    print(f' {kind:7s} m={m:2d} M={M:7.2f} max_k E int chi_k = {occ.mean(0).max():7.3f}  max_k E int chi_k/(80 S_k) = {(occ.mean(0) / (80 * S)).max():.2e}  share of paths with all |u_j|>=1.95 at the end: {np.mean(np.all(np.abs(u) >= 1.95, axis=1)):.3f}', flush=True)
print('part 2: section 4.14 end to end')
def field(V, b, G):
    # y >= 0 minimises E h_K(g y) subject to <y,b> = 1; V(g) = maximiser; returns f_j = E g_j V(g) (rows j)
    m = len(b)
    def obj(l):
        y = np.exp(l); s = y @ b; y = y / s; A = (G * y) @ V.T; i = np.argmax(np.abs(A), axis=1); sg = np.sign(A[np.arange(len(G)), i]); v = V[i] * sg[:, None]
        val = np.mean(np.abs(A[np.arange(len(G)), i])); gr = np.mean(G * v, axis=0)   # d/dy_j
        return val, (gr / s - (gr @ y) * b / s) * np.exp(l), v
    r = minimize(lambda l: obj(l)[:2], -np.log(b), jac=True, method='L-BFGS-B', options=dict(maxiter=300)); v = obj(r.x)[2]
    F = (G.T @ v) / len(G)                       # F[j] = E g_j V(g) in R^m
    lam = np.max(b / np.maximum(np.diag(F), 1e-9)); return lam * F, lam   # scaled so that x_j(f_j) >= b_j, ||f|| <= lam
for m, N in [(4, 6), (6, 9), (8, 12), (8, 40)]:
    V = rng.normal(size=(N, m)) * np.exp(rng.normal(size=(N, m))); V /= np.linalg.norm(V, axis=1).max(); G = rng.normal(size=(6000, m))
    a = np.exp(-rng.uniform(0, 2.5, m)); a /= np.linalg.norm(a); b = a.copy(); C0 = None
    for it in range(60):
        F, lam = field(V, b, G); H = np.abs(F.T)      # H_ij = |x_i(f_j)|
        if C0 is None or np.sum(H ** 2) > C0 ** 2 * (b @ b): C0 = 1.1 * max(1, np.sqrt(np.sum(H ** 2) / (b @ b)))
        C1 = 4 * C0 ** 2; M = 8 * C1; h2 = (H ** 2).sum(0)
        W = H ** 2 * np.minimum(1, C1 * b ** 2 / np.maximum(h2, 1e-300)) * a[None, :] ** 2 / (a[:, None] ** 2 * b[None, :] ** 2); P = W / M
        S = M * np.linalg.solve(np.eye(m) - 2 * P, np.ones(m)); new = np.sqrt(h2 / C1 + a ** 2 * S); ch = np.linalg.norm(new - b) / np.linalg.norm(b); b = .5 * (b + new)
        if ch < 1e-6: break
    F, lam = field(V, b, G); theta = a / np.diag(F); T = (F.T * theta[None, :]) / a[:, None]     # T_ij = x_i(f_j) theta_j / a_i
    z = rng.choice([0, 1]) * a * rng.normal(size=m); occ, u, X = run(T, z / a, paths=800)
    Finf = (X * theta) @ F; dual = np.max(np.abs(Finf @ np.linalg.pinv(np.eye(m)).T @ np.eye(m)), axis=1)
    # norm of Finf in K: minimal sum |mu_i| with sum mu_i v^i = Finf (linear programs for a few paths)
    from scipy.optimize import linprog
    nm = [linprog(np.ones(2 * N), A_eq=np.hstack([V.T, -V.T]), b_eq=Finf[p], bounds=[(0, None)] * (2 * N), method='highs').fun for p in range(60)]
    solved = np.all(np.abs(z + Finf) >= 1.9 * a, axis=1)
    print(f' m={m} N={N} fixed point change={ch:.1e} |b|={np.linalg.norm(b):.1f} (r={np.sqrt(15*C1):.1f}) Lambda_b={lam:.1f} max a^2S/b^2={np.max(a**2*S/b**2):.3f} max h_j^2/(C1 b_j^2)={np.max(h2/(C1*b**2)):.3f} max E int chi={occ.mean(0).max():.2f} solved paths={solved.mean():.3f} median ||F||_K={np.median(nm):.2f} max={np.max(nm):.2f}', flush=True)
