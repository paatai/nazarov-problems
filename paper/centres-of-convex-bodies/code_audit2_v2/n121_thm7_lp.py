# Curated by Paata Ivanisvili
# Second paper audit of N121: independent test (evidence only) of Theorem 7 by linear programming.
# Unknown: the support function h on a grid of n directions.  Constraints: h_P <= h <= 1 (P = contact points, 0 in conv P) and convexity
# h(t-d)+h(t+d)-2cos(d)h(t) >= 0.  Maximize int h*(sin-kappa) = pi*(s_2 - kappa*wbar).  Theorem 7: the maximum is <= 0 for every P, and 0 only for P = {(+-1,0)} (up to O(1/n^2)).
import numpy as np, math
from scipy.optimize import linprog
from scipy.sparse import diags, lil_matrix
kap = 0.194512095398551978
def setup(N):
    global n, d, th, C, w
    n = N; d = 2*math.pi/n; th = np.arange(n)*d; C = lil_matrix((n, n))
    for i in range(n): C[i, (i-1) % n] = -1; C[i, (i+1) % n] = -1; C[i, i] = 2*math.cos(d)
    C = C.tocsr(); w = (np.sin(th)-kap)*d
def val(P):
    hP = np.max(np.cos(th[None, :]-np.array(P)[:, None]), axis=0)
    r = linprog(-w, A_ub=C, b_ub=np.full(n, 1e-12), bounds=np.c_[np.minimum(hP, 1), np.ones(n)], method='highs')
    return -r.fun if r.status == 0 else float('nan'), r.x
for N in (720, 1440, 2880):
    setup(N); v0, h0 = val([0, math.pi]); a = n//4
    while h0[a-1] > 1-1e-7: a -= 1
    print("P0 = {(+-1,0)}, n = %d: maximum of pi*(s_2-kappa*wbar) = %.3e; the maximizer has h = 1 from theta = %.4f (alpha_0 = 0.29377)" % (n, v0, th[a]))
setup(720)
print("pairs:", ["%.2f:%.4f" % (p, val([p, p+math.pi])[0]) for p in (0.02, 0.05, 0.1, 0.3, 0.8, 1.2, math.pi/2)])
rng = np.random.default_rng(5); best = (-9, None); k = 0
while k < 250:
    p = np.sort(rng.uniform(0, 2*math.pi, 3)) if k % 2 else np.sort(np.array([0, math.pi, 1.5*math.pi])+rng.normal(size=3)*np.array([0.2, 0.2, 0.9])) % (2*math.pi)
    p = np.sort(p); g = np.diff(np.append(p, p[0]+2*math.pi))
    if g.max() >= math.pi: continue
    k += 1; v = val(p)[0]
    if v > best[0]: best = (v, p)
print("250 triples: largest maximum = %.4e at" % best[0], best[1])
