# Curated by Paata Ivanisvili
# Evidence only (plane): Gauss-Newton search for K = -K without an axis of symmetry, K_delta = lambda K; near-disc starts. Usage: python3 search_planar_general.py [seed]
import numpy as np, sys
P=np.pi/2
## (2) search for planar solutions: cap area at level lam*h(phi) constant, h = sum c_j cos(2 j phi), h(0)=h(pi/2)=1
P = np.pi / 2
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
JJ = 6
m = np.concatenate([2*np.arange(JJ+1), 2*np.arange(1,JJ+1)])
nc = JJ+1
J = len(m)-1
gx, gw = np.polynomial.legendre.leggauss(32)
phis = (np.arange(28) + 0.5) / 28 * np.pi
tab = np.linspace(0, np.pi, 700)
def basis(p):
    e = np.multiply.outer(p, m); C, S = np.cos(e), np.sin(e)
    B0 = np.concatenate([C[..., :nc], S[..., nc:]], -1); B1 = np.concatenate([-S[..., :nc], C[..., nc:]], -1) * m
    return B0, B1, -B0 * m * m
T0, T1, T2 = basis(tab)
def F(c, p):
    b = basis(p); return b[0] @ c, b[1] @ c, b[2] @ c
def X(c, p):
    h, h1, _ = F(c, p); return h * np.sin(p) + h1 * np.cos(p), h * np.cos(p) - h1 * np.sin(p)
def newton(c, ph, lev, p):
    left = p < ph
    lo, hi = (ph - np.pi, ph) if left else (ph, ph + np.pi)
    for _ in range(80):
        x, z = X(c, p); s = x * np.sin(ph) + z * np.cos(ph) - lev
        if (s > 0) == left: hi = p
        else: lo = p
        h, h1, h2 = F(c, p); d = (h + h2) * np.sin(ph - p)
        q = p - s / d if d != 0 else (lo + hi) / 2
        if not (lo < q < hi): q = (lo + hi) / 2
        if abs(q - p) < 1e-14: return q
        p = q
    return p
def res(c, lam):
    H, H1, H2 = T0 @ c, T1 @ c, T2 @ c
    if H.min() < 0.1 or (H + H2).min() < 1e-3: return None
    A = []
    g0 = np.arccos(lam)
    for ph in phis:
        lev = lam * F(c, np.array(ph))[0]
        p1, p2 = newton(c, ph, lev, ph - g0), newton(c, ph, lev, ph + g0)
        p = (p1 + p2) / 2 + (p2 - p1) / 2 * gx; h, h1, h2 = F(c, p)
        a, b = X(c, p1), X(c, p2)
        A.append((h * (h + h2) * gw).sum() * (p2 - p1) / 4 - abs(a[0] * b[1] - a[1] * b[0]) / 2)
    A = np.array(A)
    return np.concatenate([(A - A.mean()) / max(lam, 0.05), [5 * (c[0] - 1), 5 * c[1], 5 * c[nc]]])
e0 = np.eye(J+1)[0]; print('disc residual', np.abs(res(e0, 0.5)).max())
for lam in (0.8, 0.5, 0.3, 0.12):
    ok = fail = 0; far = 0; st = 0
    while ok + fail < 10:
        c = e0.copy(); amp = rng.uniform(0.2, 1.2)
        for j in range(2, 5): c[j] = rng.normal()*amp/(1+j*j)/1.5; c[nc+j-1] = rng.normal()*amp/(1+j*j)/1.5
        G = res(c, lam)
        if G is None: continue
        s0 = np.abs(T0 @ c - 1).max()
        if s0 < 0.04: continue
        mu = 1e-4
        for it in range(40):
            D = np.empty((len(G), J + 1)); good = True
            for j in range(J + 1):
                e = np.zeros(J + 1); e[j] = 1e-6; u, v = res(c + e, lam), res(c - e, lam)
                if u is None or v is None: good = False; break
                D[:, j] = (u - v) / 2e-6
            if not good: break
            d = np.linalg.solve(D.T @ D + mu * np.eye(J + 1), -D.T @ G); T = res(c + d, lam)
            if T is not None and np.linalg.norm(T) < np.linalg.norm(G): c, G, mu = c + d, T, max(mu / 8, 1e-15)
            else: mu *= 8
            if np.linalg.norm(G) < 1e-11 or mu > 1e6: break
        if np.linalg.norm(G) < 1e-9: ok += 1; far = max(far, np.abs(T0 @ c - 1).max()); st = max(st, s0)
        else: fail += 1
    print('general symmetric, lambda=%.2f: converged %d, not converged %d, start max|h-1| up to %.3f, limit max|h-1| <= %.1e' % (lam, ok, fail, st, far), flush=True)
