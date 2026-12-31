# Curated by Paata Ivanisvili
# Own tests for Sections 4 and 5: Martin functions from the linear system for the critical points (Gauss-Chebyshev), random finite unions. Evidence only.
import numpy as np
rng = np.random.default_rng(4); K = 400; th = (np.arange(K)+.5)*np.pi/K; cs = np.cos(th)
class U:
    def __init__(s, I):
        s.I = np.array(I, float); N = len(I); s.N = N; a, b = s.I[:, 0], s.I[:, 1]; s.c = (a+b)/2; s.r = (b-a)/2; scale = (b.max()-a.min())/2; mid = (b.max()+a.min())/2; s.sc, s.mid = scale, mid
        M = np.zeros((N, N)); R = np.zeros(N)
        for i in range(N):
            x = s.c[i]+s.r[i]*cs; w = 1/np.sqrt(np.prod([np.abs((x-a[j])*(x-b[j])) for j in range(N) if j != i], axis=0)) if N > 1 else np.ones(K); X = (x-mid)/scale
            for k in range(N): M[i, k] = np.mean(w*X**k)
            R[i] = -np.mean(w*X**N)
        co = np.linalg.solve(M, R); s.xi = np.sort(np.roots(np.r_[1, co[::-1]]).real)*scale+mid
    def u(s, x):                                                       # int_a^x of |u'| with the sign, x inside component i: substitution x = c + r cos
        x = np.atleast_1d(np.asarray(x, float)); out = np.zeros(len(x))
        for n, y in enumerate(x):
            i = [j for j in range(s.N) if s.I[j, 0] < y < s.I[j, 1]]
            if not i: continue
            i = i[0]; t1 = np.arccos((y-s.c[i])/s.r[i]); g, w = np.polynomial.legendre.leggauss(80); t = t1+(np.pi-t1)*(g+1)/2; X = s.c[i]+s.r[i]*np.cos(t)
            f = np.prod([np.abs(X-z) for z in s.xi], axis=0)/np.sqrt(np.prod([np.abs((X-s.I[j, 0])*(X-s.I[j, 1])) for j in range(s.N) if j != i], axis=0)) if s.N > 1 else np.abs(X-s.xi[0])
            out[n] = np.sum(w*f*np.sign(s.xi[i]-X))*(np.pi-t1)/2
        return out
    def h(s): return s.u(s.xi)
aD = lambda D: 2*np.sqrt(D*(1+D))/(1+2*D)
def rnd(N):
    l = rng.dirichlet(np.ones(N)*rng.choice([.4, 1, 3])); l = np.maximum(l, 2e-3); l /= l.sum(); g = np.exp(rng.normal(-1.5, 1.5, N-1)); x = 0; I = []
    for i in range(N): I.append((x, x+l[i])); x += l[i]+(g[i] if i < N-1 else 0)
    return I
m18 = 9; m13 = 9; c13 = 9; mcl = 9; mcr = 9; ctl = 9
for t in range(4000):
    N = int(rng.integers(2, 6)); I = rnd(N); E = U(I); h = E.h(); gaps = np.array([I[i+1][0]-I[i][1] for i in range(N-1)]); i0 = int(rng.integers(0, N))
    if abs(E.u([ (I[0][0]+I[0][1])/2 ])[0]) < 0: continue
    right = sorted(rng.choice(np.arange(i0+1, N), size=int(rng.integers(0, N-i0)), replace=False)) if i0 < N-1 else []; left = sorted(rng.choice(np.arange(0, i0), size=int(rng.integers(0, i0+1)), replace=False))[::-1] if i0 else []
    s = 2*h[i0]
    for side in (right, left):
        p = i0
        for j in side: g = gaps[min(p, j):max(p, j)].sum(); s += 2*aD(g)*h[j]; p = j
    m18 = min(m18, 1-s)
    if N >= 3:
        tr = rng.choice(N, 3, replace=False); D = min(gaps[min(i, j):max(i, j)].sum() for i, j in ((tr[0], tr[1]), (tr[0], tr[2]), (tr[1], tr[2]))); m13 = min(m13, 1-2*h[tr[0]]-2*aD(D)*(h[tr[1]]+h[tr[2]])); c13 = min(c13, 1-2*h[tr[0]]-2*min(1, 1.15*aD(D))*(h[tr[1]]+h[tr[2]]), 1-2*h.sum() if False else 9)
        ctl = min(ctl, 1-2*(h[tr[0]]+h[tr[1]]+h[tr[2]]))
    M = U(I[:-1]); mcr = min(mcr, np.min(E.xi[:-1]-M.xi))              # Lemma 4.5
    b = I[-2][1]; L = sum(q-p for p, q in I[:-1]); x = np.array([rng.uniform(*I[j]) for j in range(N-1)]); T = np.array([b-sum(max(0, q-max(p, y)) for p, q in I[:-1]) for y in x]); mcl = min(mcl, np.min(np.sqrt(np.maximum((T-b+L)*(b-T), 0))-M.u(x)))
print('Theorem 4.8: min of right side - left side %.2e | Theorem 1.3: %.2e | control (a replaced by 1): %.2e' % (m18, m13, ctl))
print('Lemma 4.5: min(xi_i - xi_i^0) = %.2e (> 0) | Lemma 4.3: min(u_{M_c}(Tx) - u_M(x)) = %.2e' % (mcr, mcl))
mn = 9; ct = 9
for t in range(200000):
    mu, p0, g = np.exp(rng.normal(0, 2, 3)); v = p0*rng.random(); A1 = v*(p0-v); tau = g+v; A2 = tau*(tau+mu); q = (p0*np.sqrt(A2/A1)-mu*np.sqrt(A1/A2))/(tau+mu/2)-2*aD(g/(mu+p0)); mn = min(mn, q); ct = min(ct, q-2*.02*aD(g/(mu+p0)))
print('Lemma 4.6: min of the difference %.2e | control (1.02 a): %.2e' % (mn, ct))
