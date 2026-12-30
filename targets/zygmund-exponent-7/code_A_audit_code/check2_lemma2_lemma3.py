# Curated by Paata Ivanisvili
# (A) Lemma 2 (two-sided extension): for random relations a (zeros inside, outside, on, near the unit circle) the exact maximum of |u(i)| subject to
#     |u| <= 1 at the first m and last m points and sum|g| <= 1 is computed by linear programming (real case); compared with (C D/m)^{2m} D.
# (B) Lemma 3 (linear Remez): best L2 constants for solid exceptional sets V (many components, several scales), compared with (1+q v Lam/kappa) Lam + log(eq).
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(1)
def lemma2(a, D):
    m = len(a)-1; nv = D+1; ng = D-m+1
    G = np.zeros((ng, nv))
    for i in range(ng): G[i, i:i+m+1] = a
    # variables u (nv), s (ng) >= |G u|
    A = np.block([[G, -np.eye(ng)], [-G, -np.eye(ng)], [np.zeros((1, nv)), np.ones((1, ng))]]); b = np.r_[np.zeros(2*ng), 1]
    bd = [(-1, 1) if (i < m or i > D-m) else (None, None) for i in range(nv)]+[(0, None)]*ng
    best = 0
    for i in {D//2, D//3, (2*D)//3, m, D-m}:
        c = np.zeros(nv+ng); c[i] = -1
        r = linprog(c, A_ub=A, b_ub=b, bounds=bd, method='highs')
        if r.status == 0: best = max(best, -r.fun)
        elif r.status == 3: return np.inf
    return best
print('(A) Lemma 2: worst value of log(max|u|/D)/(2m) - log(D/m)  (must be bounded above by log C)')
worst = -9
for m in (1, 2, 4, 6):
    for D in (2*m, 5*m, 20*m, 60*m):
        w = -9
        for tr in range(14):
            kind = tr % 7
            k = m//2; z = []
            for _ in range(k):
                r = {0: rng.random()**.5, 1: 1/rng.random()**.5, 2: 1., 3: 1+rng.normal()/D, 4: 1+rng.normal()/D, 5: rng.choice([.5, 2.]), 6: 1.}[kind]
                th = {4: rng.random()*3/D, 6: rng.random()*6/D}.get(kind, rng.random()*np.pi); z += [r*np.exp(1j*th), r*np.exp(-1j*th)]
            if m % 2: z.append({0: .3, 1: 3., 2: 1., 3: 1., 4: 1., 5: -1., 6: 1.}[kind])
            a = np.real(np.poly(z))[::-1]; a /= np.linalg.norm(a)
            v = lemma2(a, D); w = max(w, np.log(v/D)/(2*m)-np.log(D/m))
        worst = max(worst, w); print(f'  m={m} D={D}: {w:.2f}')
print('  overall', round(worst, 2))
print('(B) Lemma 3: ratio log K2 / [ (1+q v Lam/kappa) Lam + log(eq) ], kappa=1/4')
N = 20000; t = (np.arange(N)+.5)/N
def K2(A, V, kap):
    Q, _ = np.linalg.qr(A); q, r = np.linalg.qr(Q[~V]); u, s, vh = np.linalg.svd(r); s = np.maximum(s, 1e-15)
    mid = (t >= kap) & (t <= 1-kap); B = Q[mid] @ (vh.conj().T/s); return np.linalg.svd(B, compute_uv=False)[0]
mx = 0
for q in (8, 16, 32):
    for name, A in (('poly', np.polynomial.legendre.legvander(2*t-1, q-1).astype(complex)), ('AP', np.exp(2j*np.pi*np.outer(t, np.arange(q)))),
                    ('clusters', np.exp(2j*np.pi*np.outer(t, np.add.outer(np.arange(q//4)*.3, 60*np.arange(4)).ravel())))):
        for vs in ('one', 'per20', 'per100', 'twoscale', 'cantor'):
            for v0 in (.02, .08):
                if vs == 'one': V = np.abs(t-.5) < v0/2; w = v0
                elif vs.startswith('per'): p = int(vs[3:]); V = ((t*p) % 1) < v0; w = v0/p
                elif vs == 'twoscale': V = (((t*10) % 1) < v0/2) | (((t*150+.4) % 1) < v0/2); w = v0/300
                else:
                    qq = v0**.25; V = np.ones(N, bool)
                    for g_ in range(4): V &= np.abs((t*4**g_) % 1-.5) <= qq/2
                    w = 4.**-3*(1-qq)/2
                # fattened measure
                k = max(1, int(w*N)); d = np.convolve(V.astype(float), np.ones(2*k+1), 'same') > 0; v = d.mean()
                L = np.log(1/w); bound = (1+q*v*L/.25)*L+np.log(np.e*q); val = np.log(max(K2(A, V, .25), 1e-9))
                if val/bound > mx: mx = val/bound; arg = (q, name, vs, v0, round(val, 2), round(bound, 1), round(val/(q*V.mean()), 2))
print('  largest ratio', round(mx, 4), 'at (q, space, V, density, log K2, bound, log K2/(q|V|)) =', arg)
