# Curated by Paata Ivanisvili
# Hostile audit A2: Lemmas 1, 2, 3 and the step h_K(N(theta)) >= min rho_K on explicit convex bodies in R^d, d=3..6, WITHOUT symmetry, with rho_K^n+rho_L^n=2 (H1), not (H2).  Floating point.
# rho_K^n = 1+o(t), o(t) = sum c_i <A_i,t>^{k_i}, k_i odd: gradient and Hessian on the sphere are explicit.  In Lemma 2, varrho is replaced by S_K(S)/omega; in Lemma 3, 2 varrho by s_K(n_1)+s_K(-n_1).
import numpy as np
from scipy.optimize import minimize
from math import log, exp, sqrt, pi
print('Curated by Paata Ivanisvili\n'); rng = np.random.default_rng(11); cn = {2: 2*log(2), 3: 1.5, 4: 2/3*(1+2*log(2)), 5: 5/3}
class Body:
    def __init__(s, d, amp): s.d, s.n = d, d-1; s.k = np.array([1, 3, 3, 5]); A = rng.normal(size=(4, d)); s.A = A/np.linalg.norm(A, axis=1)[:, None]; c = rng.normal(size=4)*np.array([1, .8, .8, .5]); s.c = amp*c/np.abs(c).sum()
    def loc(s, t):                                            # t: (m,d) unit vectors -> rho^n, v (tangent vectors in R^d), det B, tr B, min eigenvalue of B
        y = t@s.A.T; k, c, n = s.k, s.c, s.n; o = 1+(c*y**k).sum(1); g = c*k*y**(k-1); h = c*k*(k-1)*np.where(k > 1, y**np.maximum(k-2, 0), 0); PA = s.A[None]-y[:, :, None]*t[:, None, :]
        G = np.einsum('mi,mij->mj', g, PA); H = np.einsum('mi,mij,mik->mjk', h, PA, PA); P = np.eye(s.d)[None]-t[:, :, None]*t[:, None, :]; H -= (g*y).sum(1)[:, None, None]*P
        v = G/(n*o[:, None]); Hf = H/(n*o[:, None, None])-n*v[:, :, None]*v[:, None, :]; B = P+v[:, :, None]*v[:, None, :]-Hf+t[:, :, None]*t[:, None, :]      # eigenvalue 1 added in direction t
        w = np.linalg.eigvalsh(B); return o, v, w.prod(1), w.sum(1)-1, w[:, 0]
    def geo(s, t):                                            # h_K(N), s_K(N), N, rho^n, x
        o, v, db, tb, m = s.loc(t); x = (v**2).sum(1); n = s.n; return o**(1/n)/np.sqrt(1+x), o*(1+x)**((n+2)/2)/db, (t-v)/np.sqrt(1+x)[:, None], o, x
unit = lambda T: T/np.linalg.norm(T, axis=-1, keepdims=True)
def polish(f, t0):                                            # maximize f on the sphere from t0
    F = lambda z: -f(unit(z)[None])[0]; z = t0
    for _ in range(4): z = unit(minimize(F, z, method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-15, maxiter=6000, maxfev=6000, initial_simplex=np.vstack([z, z+1e-3*rng.normal(size=(len(z), len(z)))]))).x)
    return z
def g(al, Q, n): return Q*al+(2-al)**(n+1)/(2-Q**(-1/n)*al)**n
for d in (3, 4, 5, 6):
    n = d-1; T = unit(rng.normal(size=(60000, d))); st = [9.]*6; cnt = 0; Qm = 0; tries = 0; frac = 0
    while cnt < 40 and tries < 4000:
        tries += 1; K = Body(d, rng.uniform(.1, .95)); o, v, db, tb, m = K.loc(T)
        if m.min() < .02 or o.min() < .02: continue
        h, sK, N, o, x = K.geo(T); r = np.where(h < 1, sK/h**n, -1); fr = lambda t: (lambda H, S, *_: np.where(H < 1, S/H**n, -1.))(*K.geo(t)); t1 = polish(fr, T[r.argmax()]); H, S, N1, _, _ = (z[0] for z in K.geo(t1[None])); Q = S/H**n; q = Q**(-1/n); e = 1-q
        if (n+1)*q < 1: continue
        t2 = polish(lambda t: K.loc(t)[0]**(1/n)*(t@-N1), T[(o**(1/n)*(T@-N1)).argmax()]); H2, S2, N2, _, _ = (z[0] for z in K.geo(t2[None])); tm = polish(lambda t: -K.loc(t)[0], T[o.argmin()]); D = K.loc(tm[None])[0][0]
        th = -t2; hN, sN, Nn, a, xx = (z[0] for z in K.geo(th[None])); al = hN**n; vr = (o*np.sqrt(1+x)).mean(); sd = (o*np.sqrt(1+x)).std()/len(T)**.5; als = np.linspace(D, 1, 4001)
        new = [D-exp(-n*cn[n]*e), e*log(2-exp(-n*e))-(2*vr-2)+6*sd, al-D, (S+S2-g(al, Q, n))/(S+S2), (S+S2-g(als, Q, n).min())/(S+S2), 1e-6-np.linalg.norm(N2+N1)]; st = [min(u, w) for u, w in zip(st, new)]; cnt += 1; Qm = max(Qm, Q); frac += a < 1
    print('d=%d: %d bodies, Q up to %.2f, theta in Omega: %d.  Smallest slack: D-exp(-n c_n eta) %.1e | Lemma 2 %.1e | alpha-D %.1e | Lemma 3 with the actual alpha (relative) %.1e | with the infimum %.1e | normals opposite: %s' % (d, cnt, Qm, frac, *st[:5], st[5] > 0))
