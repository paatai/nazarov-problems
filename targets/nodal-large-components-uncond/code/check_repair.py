# Curated by Paata Ivanisvili
# Section 4.5, Case 2: the repair with the sign sigma of the text, plane wave. Usage: python3 check_repair.py SEED CASES R GRID V, e.g. 1 20 9 0.1 0.01.
# It stops after CASES cases of the kind 'single'; so the last line does not depend on the speed of the machine. Illustration, no proof uses it.
# Targeted test for the plane wave with a zero saddle at 0 (modes 2..2R).
# F0 = field conditioned on F0(P) = 0, grad F0(P) = 0 at a random point P.  h = h_P (modes k >= 3, h(P) = 1).
# Kept: P decides, that is, exactly one of F0 + v h, F0 - v h has four arms up to R.  s = the good sign.
# F = F0 - s v h (sectors joined inside R-1), f = F + e, e = random combination of the modes k >= 2 with f(P) = 1.5 s v, phi = max|e| on D_R, f in A_R.
# Kept: no other critical point of F in D_R has |value| < (1 + 3 max|h|) phi.
# Claim: F + 3 s phi h is in A_R.  Control: F - 3 s phi h.
import numpy as np, sys, time
from scipy.special import jv
from scipy.ndimage import label
rng = np.random.default_rng(int(sys.argv[1])); CASES = int(sys.argv[2]); R = float(sys.argv[3]); hx = float(sys.argv[4]); K = np.arange(2, int(2*R)+1); n = len(K); q2 = 2**.5; v = float(sys.argv[5])
x = np.arange(-R-.2, R+.2+hx/2, hx); X, Y = np.meshgrid(x, x, indexing='ij'); r = np.hypot(X, Y); w = np.arctan2(Y, X); sh = X.shape; inR = r < R
B = np.concatenate([[q2*jv(k, r)*np.cos(k*w) for k in K], [q2*jv(k, r)*np.sin(k*w) for k in K]]).reshape(2*n, -1); k3 = np.concatenate([K >= 3, K >= 3])
dec = np.minimum(1, (3/K)**2); dec = np.concatenate([dec, dec]); st = np.array([[0, 1, 1], [1, 1, 1], [1, 1, 0]])
def basis(P): z = np.hypot(*P); t = np.arctan2(P[1], P[0]); J = q2*jv(K, z); return np.concatenate([J*np.cos(K*t), J*np.sin(K*t)])
def jets(P, h=1e-3): a, b = np.array([h, 0]), np.array([0, h]); o, p1, m1, p2, m2 = basis(P), basis(P+a), basis(P-a), basis(P+b), basis(P-b); return o, (p1-m1)/(2*h), (p2-m2)/(2*h), (p1-2*o+m1)/h**2, (p2-2*o+m2)/h**2, (basis(P+a+b)-basis(P+a-b)-basis(P-a+b)+basis(P-a-b))/(4*h*h)
def others(c, g, P0, lim):                         # another critical point with 0.8 < |P| < R and |value| < lim ?  Newton from the minima of the gradient on the grid
    gx, gy = np.gradient(g, hx); m = gx**2+gy**2; i = m[1:-1, 1:-1]; q = (i < .06) & (r[1:-1, 1:-1] > .8) & (r[1:-1, 1:-1] < R+.1) & (abs(g[1:-1, 1:-1]) < lim+.08)
    for a, b in ((0, 1), (1, 0), (1, 1), (1, -1)):
        for t in (1, -1): q &= i <= m[1+t*a:m.shape[0]-1+t*a, 1+t*b:m.shape[1]-1+t*b]
    for a, b in zip(*np.where(q)):
        P = np.array([X[a+1, b+1], Y[a+1, b+1]])
        if np.hypot(*(P-P0)) < .25: continue
        for _ in range(8):
            o, dx, dy, xx, yy, xy = jets(P); s = np.linalg.solve(np.array([[c @ xx, c @ xy], [c @ xy, c @ yy]])+1e-9*np.eye(2), np.array([c @ dx, c @ dy])); l = np.hypot(*s); P = P-s*(min(1, .2/l) if l > 0 else 1)
            if l < 1e-7: break
        if l < 1e-5 and np.hypot(*(P-P0)) > .05 and .8 < np.hypot(*P) < R and abs(c @ basis(P)) < lim: return True
    return False
def arms(g, rho):                                  # True: no two of the four sectors at 0 are joined in D_rho; None: the small ring does not show four sectors
    A = (r < rho) & (r > .33); ring = A & (r < .75)
    for s in (1, -1):
        U = (s*g > 0) & A; loc, nn = label(U & ring, structure=st)
        if nn != 2: return None
        L, _ = label(U, structure=st)
        if set(np.unique(L[loc == 1])) & set(np.unique(L[loc == 2])): return False
    return True
t0 = time.time(); C = dict(fields=0, decides=0, joined_inside=0, f_in_AR=0, single=0, repaired=0, not_repaired=0, other_sign_works=0)
while C['single'] < CASES:
    C['fields'] += 1; z = 2+(R-3.2)*rng.random()**.5; t = rng.uniform(0, 2*np.pi); P = z*np.array([np.cos(t), np.sin(t)]); a = rng.normal(size=2*n); j = jets(P); M = np.array(j[:3]); a = a-M.T @ np.linalg.solve(M @ M.T, M @ a)
    if (a @ j[3])*(a @ j[4])-(a @ j[5])**2 > -.004: continue                             # P must be a saddle that is not degenerate
    hc = j[0]*k3; hc = hc/(hc @ hc); F0 = (a @ B).reshape(sh); h = (hc @ B).reshape(sh); p = arms(F0+v*h, R); m = arms(F0-v*h, R)
    if p is None or m is None or p == m: continue
    C['decides'] += 1; s = 1 if p else -1; Fc = a-s*v*hc; F = F0-s*v*h
    if arms(F, R-1) is not False: continue
    C['joined_inside'] += 1; d = rng.normal(size=2*n)*dec*.5; d = d+j[0]/np.linalg.norm(j[0])*np.sign(d @ j[0])*rng.uniform(0, 2); d = d*(2.5*s*v/(d @ j[0])); e = (d @ B).reshape(sh); phi = abs(e[inR]).max(); hm = abs(h[inR]).max(); f = F+e
    if arms(f, R) is not True: continue
    C['f_in_AR'] += 1
    if others(Fc, F, P, (1+3*hm)*phi): continue
    C['single'] += 1; ok = arms(F+3*s*phi*h, R); C['repaired'] += (ok is True); C['not_repaired'] += (ok is not True); C['other_sign_works'] += (arms(F-3*s*phi*h, R) is True)
    if C['single'] % 5 == 0: print(C, flush=True)
    if ok is not True: print('not repaired: |P| %.3f phi %.4f max|h| %.2f det %.3f result %s' % (z, phi, hm, (a @ j[3])*(a @ j[4])-(a @ j[5])**2, ok), flush=True)
print('time %.0f s' % (time.time()-t0)); print('END R', R, 'grid', hx, C, flush=True)
