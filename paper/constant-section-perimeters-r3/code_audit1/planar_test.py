# Curated by Paata Ivanisvili
"""Paper audit 1 (floating point, evidence only).  Random origin-symmetric polygons of perimeter 2 pi and a random point E_1 of the boundary:
(a) Lemma 5.1: A <= mu pi - 2 rho0 log D(mu,|a_0|) for random mu and random supporting lines at E_1;   (b) the table of Proposition 5.3, if (5.4) and (5.5) hold;
(c) Lemma 5.2, Step 2: the ratio of the decreases of g and of the length for random triples on a circle is >= 2;   (d) the numbers printed after Proposition 5.3."""
import numpy as np, os
from numpy.polynomial.legendre import leggauss
H = os.path.dirname(os.path.abspath(__file__))+'/../anc/'; rng = np.random.default_rng(5); T = np.array([[float(t) for t in l.split()] for l in open(H+'lower_table.txt') if l[0] != '#']); M0 = np.sqrt(np.pi**2/4-1)
def low(r): i = min(np.searchsorted(T[:, 1], r), len(T)-1); return T[i, 3]+T[i, 4]*(r-T[i, 2])
gx, gw = leggauss(60)
def logD(mu, a): t = (gx+1)*np.pi/4; z = a*(gx+1)/2; return np.log(2*mu*(np.exp(mu*np.cos(t))*np.cos(t)*gw).sum()*np.pi/4+a*(np.sinh(mu*z/np.sqrt(1+z*z))*gw).sum())
def alpha(q):
    lo, hi = 0., np.pi/2
    for _ in range(60): m = (lo+hi)/2; lo, hi = (m, hi) if m+np.cos(m) < q else (lo, m)
    return lo
def m_(d): h = np.sqrt(np.pi**2/4-d*d); return h*np.sin(alpha(np.pi/2/h))
iota = lambda d: (d**-2+m_(d)**-2)**-.5
def hull(P):
    from scipy.spatial import ConvexHull
    return P[ConvexHull(P).vertices]
def section(V, th):                                                            # V: vertices of a symmetric polygon (counterclockwise); E_1 in the direction th
    c, s = np.cos(th), np.sin(th); V = V@np.array([[c, -s], [s, c]]); n = len(V); a = np.arctan2(V[:, 1], V[:, 0]); V = V[np.argsort(a)]; W = np.roll(V, -1, 0)
    def rad(t): u = np.array([np.cos(t), np.sin(t)]); cr = V[:, 0]*W[:, 1]-V[:, 1]*W[:, 0]; e = W-V; d = u[0]*e[:, 1]-u[1]*e[:, 0]; r = np.where(d > 1e-14, cr/np.where(d > 1e-14, d, 1), np.inf); return r[r > 0].min(), np.argmin(np.where(r > 0, r, np.inf))
    r0, k = rad(0.); h, _ = rad(np.pi/2); up = V[V[:, 1] > 1e-12]; up = up[np.argsort(np.arctan2(up[:, 1], up[:, 0]))]; e = W[k]-V[k]; a0 = e[0]/e[1]
    A = r0*np.log(up[0, 1]/2/r0)+r0*np.log(up[-1, 1]/2/r0)
    for p, q in zip(up, up[1:]): L = np.log(q[1]/p[1])/(q[1]-p[1]) if abs(q[1]-p[1]) > 1e-9 else 2/(p[1]+q[1]); A += (p[0]*q[1]-p[1]*q[0])*L
    return r0, h, a0, A
worst_u, worst_l, nl, n = 9., 9., 0, 0
for it in range(60000):
    k = rng.integers(2, 6); t = rng.uniform(0, np.pi, k); r = np.exp(rng.normal(0, rng.choice([.05, .15, .3]), k)); P = np.stack([r*np.cos(t), r*np.sin(t)], 1); V = hull(np.vstack([P, -P])); per = np.linalg.norm(V-np.roll(V, -1, 0), axis=1).sum(); V = V*2*np.pi/per
    if rng.random() < .5: th = rng.uniform(0, 2*np.pi)
    else: v = V[rng.integers(len(V))]; th = np.arctan2(v[1], v[0])+rng.choice([1e-6, -1e-6])     # next to a vertex: both supporting lines
    r0, h, a0, A = section(V, th); n += 1; mu = np.exp(rng.uniform(-1.5, .7)); worst_u = min(worst_u, mu*np.pi-2*r0*logD(mu, abs(a0))-A)
    R = np.linalg.norm(V, axis=1).max()
    if .577 <= r0 and R <= M0 and h >= max(.577, m_(r0)) and h*h+r0*r0 <= np.pi**2/4 and iota(R) <= h: nl += 1; worst_l = min(worst_l, A-low(r0))
print('(a) %d polygons: smallest value of the upper bound minus A: %.5f' % (n, worst_u)); print('(b) %d of them satisfy (5.4), (5.5): smallest A - table: %.4f' % (nl, worst_l))
q = 9.
for _ in range(200000):
    b = np.sort(rng.uniform(0, np.pi/2, 3))
    if rng.random() < .5: b = np.pi/2-(np.pi/2-b)*rng.random()
    a, g, c = b; x1, x2 = (g-a)/2, (c-g)/2; q = min(q, 1.5*(1+np.cos(x1)+np.cos(x2)+np.cos(x1+x2))/(np.sin(a)+np.sin(g)+np.sin(c)))
print('(c) smallest value of the lower bound of the ratio in Step 2: %.6f' % q)
mus = np.linspace(.2, 3, 2801)
print('(d) rho0: table, best upper bound for a_0 = 0:', '; '.join('%.1f: %.3f, %.3f' % (r, low(r), min(m*np.pi-2*r*logD(m, 0.) for m in mus)) for r in (.6, .8, 1., 1.1, 1.2)), '; rhombus: %.6f' % (2*np.log(M0/2)))
print('    table at the points of the direct minimization (minimal a found in code_check_PL1/minimize.txt, minus table):', ', '.join('%.2f: %.3f' % (r, a-low(r)) for r, a in ((.58, 1.0144), (.6, .9317), (.64, .8154), (.7, .6178), (.76, .3858), (.82, .1033), (.88, -.2266), (.94, -.5998), (1., -1.0028), (1.06, -1.3325), (1.1, -1.5780), (1.14, -1.8418), (1.144, -1.8692), (1.16, -1.9230), (1.18, -1.9939), (1.2, -2.0817))))
