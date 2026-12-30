# Curated by Paata Ivanisvili
"""Test of Theorem 1 (d=1) and of its proof on a grid solution: (1); step 1; for random c0, c1, z in the quadrant, s and random coordinate splittings
that leave the quadrant: (5) and (7); and V <= L in the quadrant.
Only points in the uniform part of the grid are used. U is computed with every 4th level (too large by up to about 1e-2); the 400 smallest margins
of (4) and of L-V are recomputed with all levels.   usage: check_theorem1.py file.bin C nsamples seed   (file written by grid_levels.c)"""
import sys, numpy as np
fn, C, N, rng = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), np.random.default_rng(int(sys.argv[4]))
f = open(fn, 'rb'); n, K = np.fromfile(f, np.int32, 2); Q = np.fromfile(f, float, 1)[0]; z = np.fromfile(f, float, n); tk = np.fromfile(f, float, K+1); f.close()
o = 8+8+8*n+8*(K+1); h = np.memmap(fn, float, 'r', offset=o, shape=(n, n)); H = np.memmap(fn, float, 'r', offset=o+8*n*n, shape=(K+1, n, n)); st = z[1]
m = int(round(1.55*C/st)); m = min(m, int(np.max(np.where(abs(np.diff(z)-st) < 1e-9)[0]))); S = np.array(H[::4, :m+1, :m+1]); T = tk[::4]
def U(a, b, s):  # min over levels of t(1-s/Q)+H_t(a,b)+s-(a+b)/2 (an upper bound of the grid function), bilinear in (a,b); s-|x| if min<=0
    i = np.clip((a/st).astype(int), 0, m-1); j = np.clip((b/st).astype(int), 0, m-1); u, v = a/st-i, b/st-j; r = np.full(a.shape, np.inf)
    for k in range(len(T)): r = np.minimum(r, T[k]*(1-s/Q)+(1-u)*(1-v)*S[k, i, j]+u*(1-v)*S[k, i+1, j]+(1-u)*v*S[k, i, j+1]+u*v*S[k, i+1, j+1])
    return np.where(np.minimum(a, b) <= 0, s-abs(b-a)/2, r+s-(a+b)/2)
D = lambda c: np.interp(c, z, Q-z+np.array(np.diag(h)))
c = np.arange(0, C-2*st, st); print("Q=%g, C=%.3f: min over c of U(c,c,Q)/[(Q/2)(1-sqrt(c/C))^2] = %.2f (must be >= 1)" % (Q, C, (D(c)/(Q/2*(1-np.sqrt(c/C))**2)).min()))
c0 = C*rng.uniform(.2, .97, N); c1 = c0+(C-c0)*rng.uniform(.05, .95, N); dl = D(c0); th = 1-c0/c1; A = 2*dl/Q; nu = th/A; e = 1.5*C-c1
a, b = c1+e*rng.random(N)**2, c1+e*rng.random(N)**2; s = 1+(Q-1)*rng.random(N)**.5; Ux = U(a, b, s); za, zb = nu*(a-c1), nu*(b-c1); ok = np.maximum(za, zb) < z[m]
L = A*U(np.minimum(za, z[m]), np.minimum(zb, z[m]), s); x = abs(b-a)/2
def Ufull(a, b, s):
    i, j = min(int(a/st), m-1), min(int(b/st), m-1); u, v = a/st-i, b/st-j; q = np.array(H[:, i:i+2, j:j+2])
    return (tk*(1-s/Q)+(1-u)*(1-v)*q[:, 0, 0]+u*(1-v)*q[:, 1, 0]+(1-u)*v*q[:, 0, 1]+u*v*q[:, 1, 1]).min()+s-(a+b)/2
ins = np.maximum(a, b) <= z[m]; rhs = s/Q*dl-th*x
for name, R0, sel in (("(4)", rhs, ins), ("V<=L in the quadrant", L, ins & ok)):
    q = np.where(sel, R0-Ux, np.inf); k = np.argsort(q)[:400]; full = [R0[l]-Ufull(a[l], b[l], s[l]) for l in k]
    print("%s: %d points, %d negative with every 4th level (min %.2e); the 400 smallest margins with all levels: min = %.2e" % (name, sel.sum(), (q < 0).sum(), q.min(), min(full)))
D1 = (Q-1)*rng.random(N); r = rng.random(N)*1.6*C; ap = a-r; am = a+r  # b fixed, a+ = a-r possibly outside; weights: which side gets m'>m is random
sg = rng.random(N) < .5; wp = np.where(sg, s+D1, np.maximum(s-D1, 1)); wm = 2*s-wp; mp = np.maximum(1, wp/Q); mm = np.maximum(1, wm/Q); good = (ap < c1) & (am < z[m]) & (b <= z[m]) & (wm >= 1) & (wp >= 1) & ok & (np.minimum(mp, mm) == 1)
R = .5*mp*U(ap, b, wp/mp)+.5*mm*U(am, b, wm/mm); E = .5*(abs(b-ap)+abs(b-am))/2
print("(5): min(right-left) = %.2e;  (7): min(L-left) = %.2e  (%d splittings that leave the quadrant)" % ((s/Q*dl-th*E-R)[good].min(), (L-R)[good].min(), good.sum()))
