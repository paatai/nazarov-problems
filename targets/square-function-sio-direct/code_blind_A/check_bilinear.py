# Curated by Paata Ivanisvili
# Blind reconstruction A.  Test of Proposition 7.1 (evidence only).  As w(s,t) is arbitrary with |w| <= 1 + log(t/s), 7.1 implies
#   B := int int_{delta<=s<=t} (1+log(t/s)) |int (k_s*nu).(k'_t*nu) dnu| ds/s dt/t  <= C (int |R_delta nu|^2 dnu + Lambda^2 |nu|).
# Printed: the ratio B/(...) and the same ratio without absolute values, for two profiles h, h' in C_c^oo((1/2,2)), and the control in which X/|X|^2 is replaced by
# the even kernel 1/|X| (no cancellation: this ratio has to grow with the number of scales).
# usage: python3 check_bilinear.py            (all families)
#        python3 check_bilinear.py corners    (numerator and denominator separately for the four corners set, generations 2-5)
import sys
import numpy as np
rng = np.random.default_rng(4)
bump = lambda r, c, w: np.where(np.abs(r-c) < w, np.exp(-1/np.maximum(1-((r-c)/w)**2, 1e-12)), 0.0)
h1 = lambda r: bump(r, 1.0, .45); h2 = lambda r: bump(r, 1.35, .6)-.8*bump(r, .8, .25)

def run(P, full=False):
    n = len(P); w = 1/n; d = 1/n; D = P[:, None]-P[None, :]; r = np.abs(D); off = ~np.eye(n, dtype=bool); rs = np.where(off, r, 1.0)
    R = w*np.where(off & (r > d), D/rs**2, 0).sum(1); R2 = w*np.sum(np.abs(R)**2)
    L2 = max((np.sum(r <= s, axis=1)*w).max()/s for s in np.exp(np.arange(np.log(d), np.log(2*r.max())+.01, np.log(2)/2)))**2
    dt = np.log(2)/3; T = np.arange(np.log(d), np.log(4*r.max()), dt); U, V, E, F = [], [], [], []
    for t in np.exp(T):
        a = np.where(off, h1(rs/t), 0); b = np.where(off, h2(rs/t), 0)
        U.append(w*(a*D/rs**2).sum(1)); V.append(w*(b*D/rs**2).sum(1)); E.append(w*(a/rs).sum(1)); F.append(w*(b/rs).sum(1))
    U, V, E, F = map(np.array, (U, V, E, F)); G = w*np.real(U@np.conj(V).T); H = w*(E@F.T); lag = T[None, :]-T[:, None]; W = np.where(lag >= -1e-9, 1+np.maximum(lag, 0), 0)*dt*dt
    if full: return np.sum(W*np.abs(G)), R2, L2
    return np.sum(W*np.abs(G))/(R2+L2), np.sum(W*G)/(R2+L2), np.sum(W*np.abs(H))/(R2+L2)

def curve(L, ang):
    pts = np.array([0, 1], complex)
    for j in range(L):
        a, b = pts[:-1], pts[1:]; m = (a+b)/2+1j*(b-a)*np.tan(ang(j))/2*rng.choice([-1, 1], len(a)); new = np.empty(2*len(a)+1, complex); new[0::2] = pts; new[1::2] = m; pts = new
    return (pts[:-1]+pts[1:])/2
def cantor(L, gap):
    p = np.zeros(1)
    for j in range(L): p = np.concatenate([p*(1-gap(j))/2, p*(1-gap(j))/2+(1+gap(j))/2])
    return p+0j
def corners(L):
    P = np.zeros(1, complex)
    for j in range(L//2): P = np.concatenate([P/4+c for c in (0, .75, .75j, .75+.75j)])
    return P
def lacunary(L):                                        # density oscillates: segments of length 4^-j at distance 2^-j
    return np.concatenate([2.0**-j+4.0**-j*np.linspace(0, 1, max(2, 2**L//4**j)) for j in range(0, L//2+1)])+0j
if len(sys.argv) > 1:
    q = [run(corners(L), True) for L in (4, 6, 8, 10)]
    print("four corners, generations 2-5: B, int |R|^2, Lambda^2, and the increments of B and int |R|^2 per generation")
    for i, (b, r2, l2) in enumerate(q): print("  %d : %.4f %.4f %.3f" % (i+2, b, r2, l2), "" if i == 0 else " increments %.4f %.4f, quotient %.4f" % (b-q[i-1][0], r2-q[i-1][1], (b-q[i-1][0])/(r2-q[i-1][1])))
    sys.exit()
print("ratio with absolute values | ratio with signs | control (even kernel)")
for name, F in (("segment", lambda L: np.linspace(0, 1, 2**L)+0j), ("circle", lambda L: np.exp(2j*np.pi*np.arange(2**L)/2**L)/6), ("curve, angle .5 random", lambda L: curve(L, lambda j: .5)),
                ("curve, angle 1/sqrt j", lambda L: curve(L, lambda j: 1/np.sqrt(j+1))), ("Cantor gaps 1/(j+2)", lambda L: cantor(L, lambda j: 1/(j+2))), ("Cantor gaps .3", lambda L: cantor(L, lambda j: .3)),
                ("four corners", corners), ("lacunary segments", lacunary), ("random points", lambda L: rng.random(2**L)+1j*rng.random(2**L))):
    for L in (6, 8, 10, 11):
        if name == "four corners" and L % 2: continue
        P = F(L); a, b, c = run(P); print("  %-24s N = %4d : %.4f | %+.4f | %.3f" % (name, len(P), a, b, c), flush=True)
