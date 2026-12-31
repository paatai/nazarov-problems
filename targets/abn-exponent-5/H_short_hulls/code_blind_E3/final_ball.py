# Curated by Paata Ivanisvili
# Rigorous (ball arithmetic) version of final_checks.py: statement 5 of file E2 for (.89,1.08) and statement 5 of file E3. Floating point is used only to FIND the numbers; every inequality used is verified with ball.upper.
import numpy as np, time
from flint import arb
from exact import level
from ball import upper
d = np.load('certificate.npz'); m, Ph = d['m'], d['Ph']; TAR = 1/1.08; T = arb(100)/108; t0 = time.time(); count = 0
def Phi(x):                          # ball for Phi(x), x > m_1, by exact linear interpolation
    x = arb(x); xf = float(x.mid()); k = int(np.searchsorted(m, xf)); k = min(max(k, 2), len(m)-1); a, b = arb(m[k-1]), arb(m[k]); assert a <= x and x <= b; return arb(Ph[k-1])+(arb(Ph[k])-arb(Ph[k-1]))*(x-a)/(b-a)
def ub(L, g, j):                     # rigorous upper bound for the level of block j; L, g floats or balls
    global count; count += 1; F = lambda x: float(x.mid()) if isinstance(x, arb) else float(x); lev, al, z, il = level([[F(x)] for x in L], [[F(x)] for x in g], j, full=True); return upper(L, g, j, (al[0], z[0], il[0]))
def root(f, lo, hi, n=60):
    for _ in range(n): c = np.sqrt(lo*hi); lo, hi = (c, hi) if f(c) > 0 else (lo, c)
    return hi
def down(x): return float((x.mid()-x.rad()))*(1-1e-15)-1e-15
# (1) file E2, statement 5
g0 = 3.3e-5; assert ub([.8, .2], [g0], 0) < T and arb(8)/10 <= arb(.8)+arb(1e-15); cc = lambda s: down(arb(100)/89-1-Phi(s))-1e-9; n = 12; ms = [k/100 for k in range(n)]; lo = [0.]*n; hi = [9.]*n; done = False
for it in range(30):
    l2 = [max([lo[i]]+[cc((i+k)/100)-hi[k] for k in range(n) if 0 < i+k <= 13]) for i in range(n)]; l2 = [max(l2[i:]) for i in range(n)]; h2 = list(hi)
    for i in range(1, n):
        for k in [0]+[k for k in range(1, n) if l2[k] > g0*1.01]:
            if k == 0: L0, g1, j0 = (lambda R: ([1-ms[i], ms[i]], [R], 0))(0), None, 0
            conf = (lambda R: ([arb(100-i)/100, arb(i)/100], [R], 0)) if k == 0 else (lambda R, q=l2[k]: ([arb(k)/100, arb(100-i-k)/100, arb(i)/100], [q, R], 1))
            fl = lambda R: level([[float(x.mid())] for x in conf(R)[0]], [[float(x)] for x in conf(R)[1]], conf(R)[2])[0]-(TAR-2e-6)
            if hi[i] < 9 and k > 0 and fl(h2[i]*.98) > 0: continue            # no real improvement
            if fl(.5) > 0: continue
            if fl(1e-12) <= 0: R = 1e-12
            else: R = root(fl, 1e-12, .5, 40)
            assert ub(*conf(R)) < T; h2[i] = min(h2[i], R)
    h2 = [min(h2[:i+1]) for i in range(n)]; print('round', it+1, 'lower', [round(float(x), 4) for x in l2], 'upper', [round(float(x), 4) if x < 9 else '*' for x in h2], flush=True)
    if any(l2[i] > h2[i] for i in range(n)): print('(1) CONTRADICTION in round', it+1, 'at m =', [ms[i] for i in range(n) if l2[i] > h2[i]], ' verified levels', count, 'time %.0f' % (time.time()-t0), flush=True); done = True; break
    lo, hi = l2, h2
assert done
# (2) file E3, statement 5
psi = lambda e: down(1-ub([arb(864)/1000, arb(136)/1000], [e], 0)); fV = lambda g, mm, e: level([[1+e-mm], [mm]], [[g]], 0)[0]-1+1e-13; ea = 1e-7; FF = [1.03, 1.06, 1.1, 1.15, 1.2, 1.3, 1.4, 1.5, 1.7, 2, 2.5, 3, 4, 5, 7, 10, 20, 30, 60, 100, 300, 1000, 3000]; A = []; B = []; two = arb(0); PF = lambda x: np.interp(x, m, Ph)
while True:
    P = psi(ea)
    if P > .11: break
    eb = ea*1.02 if ea > .02 else (ea*1.05 if ea > 1e-3 else ea*1.5); mm = eb*np.array(FF); mm = mm[mm < .13]; G = np.array([root(lambda g: fV(g, x, eb), 1e-14, .5, 45) if fV(.5, x, eb) < 0 else 9. for x in mm]); w = eb+G+PF(2*mm); k = int(np.argmin(w)); M, g = float(mm[k]), float(G[k]); X = arb(1)+arb(eb)-arb(M)
    if P-w[k] > .001: assert ub([X, M], [g], 0) <= 1 and arb(P) > arb(eb)+arb(g)+Phi(2*arb(M)); A.append((P-w[k], ea, M))
    else:
        v = eb+3*G+PF(mm); k = int(np.argmin(v)); M, g = float(mm[k]), 1.5*float(G[k]); X = arb(1)+arb(eb)-arb(M); assert ub([X, M], [g], 0) <= 1 and arb(P) > arb(eb)+2*arb(g)+Phi(M); q = [float(x) for x in np.linspace(0, .5, 41)*M*(1+1e-12)]
        for a, b in zip(q[:-1], q[1:]):
            u = ub([b, X, arb(M)-arb(a)], [g, g], 1); assert u < 1
            if u > two: two = u
        B.append((P-v[k], ea, M, g))
    ea = eb
print('(2) symmetric cells', len(A), 'e >=', A[0][1], 'smallest margin %.5f at e = %.5f, m = %.5f' % min(A), '; two-sided cells', len(B), 'from e = %.5f, smallest margin %.5f at e = %.5f, m = %.5f, g = %.5f' % ((min(x[1] for x in B),)+min(B)), '; largest two-sided level %.6f' % float(two), '; e_1 = %.6f with Psi(e_1) >= %.6f' % (ea, P), ' verified levels', count, 'time %.0f' % (time.time()-t0))
