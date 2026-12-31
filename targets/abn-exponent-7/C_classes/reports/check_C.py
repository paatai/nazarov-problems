# Curated by Paata Ivanisvili
# KAPPA_F_B.md, Theorem C, on examples: E(S,Sigma) = log 1/(1-lambda_1), exact largest eigenvalue (Gauss-Legendre), |S| = 1, |Sigma| = T.
# (a) both sets with hull <= 1.2 measure (2-5 pieces); (b) S = K plus pieces within the reach alpha, beta (2 alpha+beta = |K| or alpha+2 beta = |K|), Sigma = 1-5 pieces anywhere. Hill climbing for E(S,Sigma)-E(interval,interval).
import numpy as np, time
rng = np.random.default_rng(12); GX = {n: np.polynomial.legendre.leggauss(n) for n in range(4, 90)}
def E(S, Z):
    hull = max(b for a, b in Z)-min(a for a, b in Z); X = []; W = []
    for a, b in S:
        n = int(12+1.7*hull*(b-a))                      # e(x xi), |xi-xi'| <= hull: more than pi*hull*(b-a)/2 nodes are needed
        if n > 89: return -9.
        x, w = GX[n]; X.append((a+b)/2+(b-a)/2*x); W.append((b-a)/2*w)
    X = np.concatenate(X); W = np.sqrt(np.concatenate(W)); D = X[:, None]-X[None]; K = np.zeros(D.shape, complex)
    for a, b in Z: K += np.exp(1j*np.pi*(a+b)*D)*(b-a)*np.sinc((b-a)*D)
    return -np.log(max(1-np.linalg.eigvalsh(K*W[:, None]*W[None])[-1], 1e-16))
def union(l, g, m):
    l = np.array(l); l = m*l/l.sum(); a = 0; B = []
    for i in range(len(l)): B.append((a, a+l[i])); a += l[i]+(g[i] if i < len(g) else 0)
    return B
def short(l, g, m, H): g = np.array(g); s = g.sum(); return union(l, g*min(1., (H-1)*m/s) if s > 0 else g, m)
def setb(p):           # p: list of (side, position in (0,1), length weight), share of K, split of the reach
    pieces, k, side = p; al, be = (k/3, k/3) if side == 0 else ((k/2, 0.) if side == 1 else (0., k/2)); out = [(0., k)]; w = np.array([q[2] for q in pieces]); w = (1-k)*w/w.sum(); R = [[], []]
    for (sd, pos, _), l in zip(pieces, w): R[sd].append((pos, l))
    for sd, reach in ((0, al), (1, be)):
        L = sum(l for _, l in R[sd]); 
        if L > reach-1e-9 and L > 0: return None
        x = 0; free = reach-L; q = sorted(R[sd]); prev = 0.
        for pos, l in q: g = free*(pos-prev); prev = pos; a = x+g; x = a+l; out.append((k+a, k+x) if sd == 0 else (-x, -a))
    return sorted(out)
def mut(v, h, lo, hi): return float(min(hi, max(lo, v+h*(hi-lo)*rng.normal())))
for T in (4., 7.):
    E0 = E([(0., 1.)], [(0., T)])                                      # hulls of Sigma up to about 6T are admitted by the number of nodes
    for cls in 'ab':
        best = -9; t0 = time.time(); n = 0
        while time.time()-t0 < 40:
            q = int(rng.integers(1, 6)); zl = list(rng.random(q)+.02); zg = list(np.exp(rng.uniform(-4, 1.5, q-1))*T)
            if cls == 'a': p = int(rng.integers(2, 6)); s = [list(rng.random(p)+.02), list(rng.random(p-1)+.01)]; mk = lambda s, zl, zg: (short(s[0], s[1], 1., 1.2), short(zl, zg, T, 1.2))
            else: p = int(rng.integers(1, 5)); s = [[(int(rng.integers(0, 2)), float(rng.random()), float(rng.random()+.05)) for _ in range(p)], float(rng.uniform(.62, .98)), int(rng.integers(0, 3))]; mk = lambda s, zl, zg: (setb(s), union(zl, zg, T))
            S, Z = mk(s, zl, zg); cur = E(S, Z) if S else -9; h = .3
            for it in range(50):
                zl2 = [mut(v, h, .005, 1) for v in zl]; zg2 = [float(v*np.exp(h*rng.normal())) for v in zg]
                s2 = [[mut(v, h, .005, 1) for v in s[0]], [mut(v, h, .002, 1) for v in s[1]]] if cls == 'a' else [[(a, mut(b, h, 0, 1), mut(c, h, .01, 1)) for a, b, c in s[0]], mut(s[1], h, .61, .99), s[2]]
                S, Z = mk(s2, zl2, zg2); n += 1
                if not S: continue
                v = E(S, Z)
                if v > cur: cur, s, zl, zg = v, s2, zl2, zg2
                else: h = max(.03, .94*h)
            if cur > best: best = cur; arg = mk(s, zl, zg)
        print(f'T = {T}, class ({cls}): {n} pairs, largest E(S,Sigma)-E(interval,interval) = {best-E0:.4f} (E of intervals {E0:.3f}); S = {[(round(float(a),3), round(float(b),3)) for a, b in arg[0]]}, Sigma: {len(arg[1])} pieces', flush=True)
