"""Theorem E: direct computation of I_q(Pi_e mu, r) from all 2^N words (evidence only).
Pi_e mu is replaced by the atomic measure on the points <b_u,e>, |u| = N (error lam^N diam E in every point)."""
import sys, math
import numpy as np
lam, gam = 0.25, 1.0
t = np.array([1.0, 0.0])
N = int(sys.argv[1]) if len(sys.argv) > 1 else 21
def rot(a, v): return np.array([math.cos(a)*v[0]-math.sin(a)*v[1], math.sin(a)*v[0]+math.cos(a)*v[1]])
def points(e, N):
    T = {k: float(rot(k*gam, t)@e) for k in range(-N, N+1)}
    b = np.zeros(1); S = np.zeros(1, dtype=np.int64)
    for i in range(N):
        tab = np.array([T[k] for k in range(-N, N+1)])
        b = np.concatenate([b, b+lam**i*tab[S+N]]); S = np.concatenate([S+1, S-1])
    return np.sort(b)
def Iq(z, r, qs):
    n = len(z)
    cnt = (np.searchsorted(z, z+r, side='right')-np.searchsorted(z, z-r, side='left'))/n
    return [float(np.mean(cnt**(q-1))) for q in qs]
d = lam*rot(gam, t)-t
e0 = np.array([-d[1], d[0]])/np.linalg.norm(d)
qs = (2, 3)
s = math.log(2)/math.log(1/lam)
R = 2.2                                                    # > diam E = at most 2|t|/(1-lam)... only a constant
print("N=%d, s=%.4f; bounds at e0: statement %.4f (q=2) %.4f (q=3); mirror %.4f (q=2) %.4f (q=3)" % (N, s, 0.43211167, 0.36782835, math.log(3)/(2*math.log(4)), math.log(7)/(4*math.log(4))))
for name, e in (("e0", e0), ("R_gam e0", rot(gam, e0)), ("generic (angle 0.3)", rot(0.3, np.array([1.0, 0.0])))):
    z = points(e, N)
    prev = None
    print(name)
    for k in range(2, N-3, 2):
        v = Iq(z, R*lam**k, qs)
        if prev: print("   r=R lam^%2d: I_2=%.4e I_3=%.4e  local exponents over two levels: q=2 %.4f, q=3 %.4f" % (k, v[0], v[1], math.log(prev[0]/v[0])/(2*math.log(1/lam)), math.log(prev[1]/v[1])/(4*math.log(1/lam))))
        prev = v
