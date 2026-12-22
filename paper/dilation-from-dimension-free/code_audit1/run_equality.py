# Curated by Paata Ivanisvili
# (1) Equality sets for the uniform measure mu on (0,1).  beta(r) = P(Y <= r) is the extremal density of Section 3 (core (0,u), parameter delta).
#     Cut (u,1) into finitely many geometric cells and give B in every cell the mass and the centroid of beta.  Then |B| = 1-u^delta EXACTLY, and s = 0 is a
#     critical point of nu_s(B)+nu_s((0,u])^delta.  If the exact computation returns the core (0,u] (for all s, all y, all z), then the quotient is 1.
# (2) Two-sided equality sets: mirror copies of (1) on both sides of a point t (this is the case p,p'>0 in Section 5.3).
# (3) A minimizing search with mu(core) in [0.05,0.95].
# (4) What a coarse grid in the condition does to the sets of (1).
import numpy as np, sys, time
from scipy.special import betainc
from scipy.optimize import minimize
from exact_sharp import *
U = Mu([(0.0, 0.0)])
def one_sided(delta, u, M):
    """geometric cells r_j = u+(1-u)(1-1/M)^j as in Section 4.1 of the paper, stopped when beta(r_j) < delta/3; the last cell is (u,r_J]"""
    beta = lambda r: 1-betainc(delta, 1-delta, np.clip(u*(1-r)/(r*(1-u)), 0, 1))
    g, w = np.polynomial.legendre.leggauss(80)
    c = [1.0]
    while beta(c[-1]) > delta/3 and len(c) < 400: c.append(u+(c[-1]-u)*(1-1/M))
    c = np.array(c[::-1]); c = np.concatenate([[u], c]); B = []; tot = 0
    for lo, hi in zip(c, c[1:]):
        r = lo+(hi-lo)*(np.sin(np.pi*g/2)+1)/2; ww = w*(hi-lo)*np.cos(np.pi*g/2)*np.pi/4       # clustering at the ends (singular derivative)
        m0 = (ww*beta(r)).sum(); m1 = (ww*r*beta(r)).sum()/m0; B.append([m1-m0/2, m1+m0/2]); tot += m0
    k = (1-u**delta-tot); B[-1][0] -= k                          # removes the quadrature error, so that |B| = 1-u^delta
    return [tuple(map(float, x)) for x in B], k
res = []
for delta in (.1, .25, .5, .75, .9):
    for u in (.05, .2, .5, .8):
        for cells in (max(4, round(2/delta)), max(8, round(4/delta))):
            B, k = one_sided(delta, u, cells); Q, c = quotient(B, delta, U)
            first = c[0] if c and c[0][0] == 0 else (0, 0); res.append((delta, u, cells, Q, first[1]-u, len(c), B, abs(k)))
eq = [r for r in res if abs(r[3]-1) < 1e-9]
print("(1) sets", len(res), " smallest quotient - 1: %.2e" % (min(r[3] for r in res)-1), "; equality |Q-1|<1e-9:", len(eq))
for r in eq[::max(1, len(eq)//8)][:8]: print("   delta %.2f u %.2f M %2d: Q-1 = %+.1e, end of core - u = %+.1e, components of the core: %d" % (r[0], r[1], r[2], r[3]-1, r[4], r[5]))
print("   not equality, examples:", [(r[0], r[1], r[2], round(float(r[3]), 6)) for r in res if abs(r[3]-1) >= 1e-9][:6])
two = []
for r in eq:
    B = r[6]
    for t in (.25, .5, .8):
        # core (0,u] scaled into both outer parts: left part (0,t): core at 0; right part (t,1): core at 1
        left = [(t*p, t*q) for p, q in B]; right = [(1-(1-t)*q, 1-(1-t)*p) for p, q in reversed(B)]
        BB = left[:-1]+[(left[-1][0], right[0][1])]+right[1:] if abs(left[-1][1]-right[0][0]) < 1e-9 else left+right
        Q, c = quotient(BB, r[0], U); two.append((Q, r[0], r[1], t, len(c), c))
two.sort(key=lambda z: z[0])
if two: print("(2) two-sided sets:", len(two), " smallest quotient - 1: %.2e" % (two[0][0]-1), "; equality:", sum(abs(z[0]-1) < 1e-9 for z in two), "; example core", [(round(float(a), 9), round(float(b), 9)) for a, b in two[0][5]])
# (4) coarse grid
def grid_core_right_end(B, delta, S, u):                          # largest x in (0,p_1) that passes only for the listed s and y = right ends of B
    R = [(1-q, 1-p) for p, q in reversed(B)]; e = 1-B[0][0]; best = e
    for j in range(len(R)): best = max(best, float(np.max(xj(np.array(S, float), R[j][0], R[j:], e, delta))))
    return 1-best
r = eq[len(eq)//2]
for name, S in (("s in {-4,4}", [-4., 4.]), ("s in {-1,1}", [-1., 1.]), ("s in {-0.1,0.1}", [-.1, .1]), ("s in {-0.1,0,0.1}", [-.1, 0., .1])):
    x = grid_core_right_end(r[6], r[0], S, r[1]); print("(4) delta %.2f u %.2f, only %-18s: apparent core (0,%.6f], apparent quotient %.6f" % (r[0], r[1], name, x, (r[1]**r[0])/x**r[0]))
# (3)
rng = np.random.default_rng(7); t0 = time.time(); best = []
def unpack(v, m):
    w = np.exp(v[:2*m+1]-np.max(v[:2*m+1])); x = np.cumsum(w/w.sum())[:-1]
    return [(float(x[2*i]), float(x[2*i+1])) for i in range(m)]
def obj(v, m, delta):
    B = unpack(v, m); mu = Mu([(0.0, float(v[2*m+1]))]); Q, c = quotient(B, delta, mu, refine=False)
    mc = sum(mu.mass(a, b) for a, b in c) if c else 0
    return Q if .05 < mc < .95 else 3.0+abs(mc-.5)
while time.time()-t0 < 300:
    m = int(rng.integers(1, 6)); delta = float(rng.choice([.1, .25, .5, .75, .9])); v = None; o = 9
    for _ in range(30):
        w = np.concatenate([rng.normal(0, 1.2, 2*m+1), [rng.normal(0, 3)]]); ow = obj(w, m, delta)
        if ow < o: v, o = w, ow
    q = minimize(obj, v, args=(m, delta), method='Nelder-Mead', options=dict(maxfev=600, xatol=1e-8, fatol=1e-12))
    B = unpack(q.x, m); mu = Mu([(0.0, float(q.x[2*m+1]))]); Q, c = quotient(B, delta, mu); best.append((Q, delta, m, B, float(q.x[2*m+1])))
best.sort(key=lambda z: z[0])
print("(3) minimizing search: %d runs, smallest quotients - 1: %s" % (len(best), ["%.1e" % (z[0]-1) for z in best[:6]]))
for z in best[:3]: print("   delta %.2f, %d intervals, s_mu %.3f, B %s" % (z[1], z[2], z[4], [(round(p, 4), round(q, 4)) for p, q in z[3]]))
