# Curated by Paata Ivanisvili
# Attempt to refute the proof of Theorem 8 (Bang's choice of signs with errors). V(y) = M y + (eps/2) |y| psi(y/|y|), M symmetric with
# M_AA, M_BB >= c0 + eps/2 and a coupling between A and B that makes M indefinite, |psi| = 1 arbitrary (nonlinear, not odd). Then (1.4), (1.5), (1.6)
# hold with eps and c0. The process of Section 9.1 is run literally. Checked: gain of P >= 16 eps in every complete phase, the process stops,
# |a 1_S| < 2 rho at the end, |v_j + u_j| >= delta a_j, |u| <= 16 eps, |v| <= 2 C.
import numpy as np
rng = np.random.default_rng(3)
def run(m, eps, c0, coupling, worst):
    k = m//2; U = np.linalg.qr(rng.normal(size=(k, k)))[0]; D = np.diag(c0 + eps/2 + rng.random(k)*(1 - c0)); E = np.diag(c0 + eps/2 + rng.random(k)*(1 - c0))
    M = np.block([[D, coupling*U], [coupling*U.T, E]]); W = rng.normal(size=(m, m))*3
    def psi(u, y):
        p = -y if worst else np.sin(W @ u + 1); n = np.linalg.norm(p); return p/n if n > 0 else p
    def V(y):
        n = np.linalg.norm(y); return M @ y + (eps/2*n*psi(y/n, y) if n > 0 else 0)
    C = max(1., np.linalg.norm(M, 2) + eps/2); d, rho = c0/4, 32*eps/c0
    a = np.abs(rng.normal(size=m))**rng.choice([1, 3]) + 1e-9; a /= np.linalg.norm(a); y = a*rng.choice([-1, 1], size=m); A = np.arange(m) < k
    P = lambda y: V(y) @ y/2
    phases = steps = 0; mingain = np.inf
    while True:
        y0, v, H = y.copy(), V(y), 0.
        while True:
            S = np.sign(y)*v < d*a
            if np.linalg.norm(a[S]) < 2*rho:
                u = np.where(S, d*a*np.where(v >= 0, 1, -1), 0)
                ok = (np.abs(v + u) >= d*a - 1e-12).all() and np.linalg.norm(u) <= 16*eps + 1e-12 and np.linalg.norm(v) <= 2*C + 1e-12
                return ok, phases, steps, mingain/eps, C/(16*eps)
            Sp = S & A if np.linalg.norm(a[S & A]) >= rho else S & ~A
            assert np.linalg.norm(a[Sp]) >= rho
            h = np.where(Sp, -2*y, 0); y = y + h; v = v + V(h); H += np.linalg.norm(h); steps += 1
            if H >= 1: break
        phases += 1; mingain = min(mingain, P(y) - P(y0)); assert H <= 3 and phases <= C/(16*eps) + 1
res = []
for m in (4, 10, 40, 200):
    for eps in (1e-2, 1e-3, 1e-4, 1e-5):
        for c0 in (.1, .5, 1.):
            for coupling in (0., 1., 3.):
                for worst in (0, 1):
                    for _ in range(6): res.append((m, eps) + run(m, eps, c0, coupling, worst))
R = np.array(res, float); g = R[:, 5]
print('runs %d, all final checks true: %s' % (len(R), bool(R[:, 2].all())))
print('runs with a complete phase: %d, most phases %d, most steps %d' % ((R[:, 3] > 0).sum(), R[:, 3].max(), R[:, 4].max()))
print('smallest gain of P in a complete phase: %.1f eps (the proof gives 16 eps)' % g[np.isfinite(g)].min())
