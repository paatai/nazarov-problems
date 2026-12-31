# Curated by Paata Ivanisvili
# NOTE_M2.md, Theorem 4 (and the stronger form 4'): exact largest eigenvalue 1-delta of P_S Q_T P_S (Gauss-Legendre), E = log(1/delta), |S| = 1.
# Bounds for A: B4 = (l1/|T|+l2/g)/2 (N >= 3), (l1/|T|+l2/(2g))/2 (N = 2);  B4p = (l1/|T|+l2(l1+l2)/(2g|T|))/2 for all N.  Hill climbing for E/(2 pi |S||T| B4p), compared with one interval of the same |T|.
import numpy as np, time
rng = np.random.default_rng(131); GX = {n: np.polynomial.legendre.leggauss(n) for n in range(4, 90)}
def E(S, Z):
    hull = max(b for a, b in Z)-min(a for a, b in Z); X = []; W = []
    for a, b in S:
        n = int(12+1.7*hull*(b-a))
        if n > 89: return None
        x, w = GX[n]; X.append((a+b)/2+(b-a)/2*x); W.append((b-a)/2*w)
    X = np.concatenate(X); W = np.sqrt(np.concatenate(W)); D = X[:, None]-X[None]; K = np.zeros(D.shape, complex)
    for a, b in Z: K += np.exp(1j*np.pi*(a+b)*D)*(b-a)*np.sinc((b-a)*D)
    return -np.log(max(1-np.linalg.eigvalsh(K*W[:, None]*W[None])[-1], 2e-15))
def union(l, g, m):
    l = np.array(l); l = m*l/l.sum(); a = 0; B = []
    for i in range(len(l)): B.append((a, a+l[i])); a += l[i]+(g[i] if i < len(g) else 0)
    return B
def bounds(l, g):
    l = np.sort(np.array(l)/np.sum(l))[::-1]; G = min(g); N = len(l)
    return .5*(l[0]+l[1]/((2 if N == 2 else 1)*G)), .5*(l[0]+l[1]*(l[0]+l[1])/(2*G))
t0 = time.time()
for T in (3., 5.):
    E0 = E([(0., 1.)], [(0., T)])
    for N in (2, 3, 4):
        best = (-9,); n = 0; viol = 0; t1 = time.time()
        while time.time()-t1 < 25:
            l = list(rng.random(N)**2+.02); g = list(np.exp(rng.uniform(-2.5, .3, N-1))); M = int(rng.integers(1, 5)); sl = list(rng.random(M)+.03); sg = list(np.exp(rng.uniform(-5, 0, M-1))); cur = -9; h = .3
            for it in range(45):
                l2 = [max(.01, v*np.exp(h*rng.normal())) for v in l]; g2 = [min(1.6, max(.05, v*np.exp(h*rng.normal()))) for v in g]; s2 = [max(.01, v*np.exp(h*rng.normal())) for v in sl]; sg2 = [min(1.5, max(.002, v*np.exp(h*rng.normal()))) for v in sg]
                e = E(union(s2, sg2, 1.), union(l2, [T*x for x in g2], T))
                if e is None: continue
                n += 1; b4, b4p = bounds(l2, g2); q = e/(2*np.pi*T*b4p)
                if e > 2*np.pi*T*b4p: viol += 1
                if q > cur: cur, l, g, sl, sg = q, l2, g2, s2, sg2
                else: h = max(.04, .94*h)
            if cur > best[0]: best = (cur, l, g, sl, sg)
        L = np.sort(np.array(best[1])/np.sum(best[1]))[::-1]
        print(f'|S||T| = {T}, N = {N}: {n} pairs, violations of E <= 2 pi |S||T| B4p: {viol}; largest quotient {best[0]:.4f} (one interval: {E0/(np.pi*T):.4f}), lengths/|T| {L.round(3)}, gaps/|T| {np.round(best[2],3)}, {len(best[3])} pieces of S', flush=True)
