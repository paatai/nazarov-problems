# Curated by Paata Ivanisvili
# Limit problem for T = two equal intervals (|T| = 1, gap g), S random, |S| = 1: levels a (function), q (each part): minimize <a,La>/2+<q,Lq>/2-(1+g)Int a+g Int q, a <= q on S, a = 0 off S, q >= 0, L = |D|.
# Test of NOTE_M2.md, Theorem 4: (d) |Z| <= |S||T|/(2g), Z = {q > 0} minus S;  (b) q <= U_{S u Z}/2 off S;  A <= (1/2+1/(4g))/2.
import numpy as np, time
rng = np.random.default_rng(4); h = 1/80.; t0 = time.time()
def lap(x):
    n = len(x); d = np.abs(np.arange(n)[:, None]-np.arange(n)[None]).astype(float); np.fill_diagonal(d, 1); K = -1/(np.pi*h*(d*d-.25)); np.fill_diagonal(K, 0)
    np.fill_diagonal(K, 4/(np.pi*h)); return K                         # exact |D| of step functions tested against step functions, row sums on Z are 0
def martin(L, I): u = np.zeros(len(L)); J = np.where(I)[0]; u[J] = np.linalg.solve(L[np.ix_(J, J)], np.ones(len(J))); return u
def solve(L, S, g, it=6000):
    n = len(S); a = np.zeros(n); q = np.zeros(n); A, Q, s = a, q, 1.; st = h*np.pi/8
    for _ in range(it):
        a1 = A-st*(L@A-(1+g)); q1 = Q-st*(L@Q+g); a1[~S] = 0; b = S & (a1 > q1); m = (a1+q1)/2; a1[b] = m[b]; q1[b] = m[b]
        neg = q1 < 0; q1[neg] = 0; a1 = np.where(neg, np.minimum(a1, 0), a1); s1 = (1+np.sqrt(1+4*s*s))/2
        A, Q = a1+(s-1)/s1*(a1-a), q1+(s-1)/s1*(q1-q); a, q, s = a1, q1, s1
    return a, q
for g in (.2, .35, .5, .8):
    out = []; W = 1.2+1/(2*g)
    for k in range(12):
        M = int(rng.integers(1, 4)); l = rng.random(M)+.1; l /= l.sum(); G = np.exp(rng.uniform(-3, 0, M-1)); x0 = 0; iv = []
        for i in range(M): iv.append((x0, x0+l[i])); x0 += l[i]+(G[i] if i < M-1 else 0)
        x = np.arange(-W, x0+W, h)+h/2; S = np.zeros(len(x), bool)
        for u, v in iv: S |= (x > u) & (x < v)
        L = lap(x); a, q = solve(L, S, g); Z = (q > 1e-6) & ~S; mS = S.sum()*h; U = martin(L, S | Z); off = Z
        out.append((Z.sum()*h/(mS/(2*g)), a.max()/(mS*(.5+1/(4*g))/2), a.max()/(mS/2), (q[off]-U[off]/2).max() if off.any() else 0., q[[0, -1]].max(), M))
    o = np.array(out); print(f'g = {g}: |Z|/(|S||T|/2g) in [{o[:,0].min():.3f}, {o[:,0].max():.3f}]; A/bound(Thm 4) <= {o[:,1].max():.3f}; A/(|S||T|/2) <= {o[:,2].max():.3f}; max(q - U/2) on Z {o[:,3].max():.1e}; q at the window ends {o[:,4].max():.1e}  [{time.time()-t0:.0f} s]', flush=True)
