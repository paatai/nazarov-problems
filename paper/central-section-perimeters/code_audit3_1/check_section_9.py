# Curated by Paata Ivanisvili
# Section 9 of main_v2.tex (evidence only): printed numbers of Lemmas 9.1 and 9.3, (P3) and Lemma 9.4 for polygons,
# the constant of Remark 9.7, the formula in the proof of Lemma 9.8 for zonotopes.
import numpy as np
from mpmath import mp, mpf, exp, log, sqrt, sin, cos, pi
mp.dps = 40
be = lambda a: sqrt(mpf(2))*a+(sqrt(mpf(2))-1)*cos(a)-sqrt(1+sin(a)**2)
r = lambda a: pi/2*sin(a)/(a+cos(a))
print('Lemma 9.1: beta(0.54) =', mp.nstr(be(mpf('0.54')), 8), ' r(0.54) =', mp.nstr(r(mpf('0.54')), 8))
a = lambda v: 4*v*v-2*(exp(v)-1)-(exp(-2*v)-1)
b = lambda v: 6*v-7*(exp(v)-1)
s0, v1, q = -log(mpf('0.57')), log(pi/2), mpf(1)/4
f = lambda x: mp.nstr(x, 8)
print('Lemma 9.3: s0 =', f(s0), ' 8a(-1/4)*16 =', f(8*a(-q)*16), ' b(-1/4)/(1/4) =', f(b(-q)/q), ' 8a(-s0)/s0^2 =', f(8*a(-s0)/s0**2), ' b(-s0)/s0 =', f(b(-s0)/s0))
print('           v1 =', f(v1), ' (8+8v1-6v1^2)^(1/2) =', f(sqrt(8+8*v1-6*v1**2)), ' |b(v1)|/v1 =', f(abs(b(v1))/v1))
N = 20000; ok = True; mn = (mpf(10), 0); mono = True; pa = pb = None
for k in range(1, N+1):
    s = s0*k/N; x, y = 8*a(-s)/s**2, b(-s)/s; g = x-y*y
    if pa is not None: mono &= x < pa and y < pb
    pa, pb = x, y; ok &= g > 0; mn = min(mn, (g, -s))
    v = v1*k/N; g = (8*a(v)-b(v)**2)/v**2; ok &= g > 0; mn = min(mn, (g, v)); ok &= a(v)/v**2 >= 1+v-mpf(3)/4*v*v
print('           8a > b^2 on a grid of', 2*N, 'points:', bool(ok), ' smallest (8a-b^2)/v^2 =', f(mn[0]), 'at v =', f(mn[1]), ' monotone for v<0:', bool(mono))
# Remark 9.7: largest c' with 2mu^2+mu b+a >= 4c'(v+mu)^2 for all mu: discriminant condition (b-8c'v)^2 <= 8(1-2c')(a-4c'v^2)
def good(c):
    for k in range(1, 2001):
        for v in (-s0*k/2000, v1*k/2000):
            if (b(v)-8*c*v)**2 > 8*(1-2*c)*(a(v)-4*c*v*v): return False
    return True
lo, hi = mpf(0), mpf(1)/2
for _ in range(20):
    m = (lo+hi)/2; lo, hi = (m, hi) if good(m) else (lo, m)
print("Remark 9.7: largest admissible c' (grid) =", f(lo), ' so c_1 = c\'/4 =', f(lo/4))
# polygons: all integrals in closed form (h is |V| cos(theta-alpha) between two normals, 1/rho likewise between two vertices)
from scipy.spatial import ConvexHull
rng = np.random.default_rng(23); n = 60000; th = 2*np.pi*(np.arange(n)+.5)/n; d = 2*np.pi/n
def order(P): return P[np.argsort(np.arctan2(P[:, 1], P[:, 0]))]
def tan2(V, W):
    """int (h'/h)^2 for the polygon with the vertices V (ordered) and the edge normals W (W[i] between V[i] and V[i+1])"""
    al = np.arctan2(V[:, 1], V[:, 0]); hi = np.arctan2(W[:, 1], W[:, 0]); lo = np.roll(hi, 1)
    D = lambda x: (x+np.pi) % (2*np.pi)-np.pi
    return np.sum(np.tan(D(hi-al))-np.tan(D(lo-al))-(D(hi-al)-D(lo-al)))
length = lambda V: np.linalg.norm(V-np.roll(V, -1, 0), axis=1).sum()
worst3 = 0; worst4 = -9; cnt = 0
for _ in range(20000):
    m = rng.integers(2, 10); V = rng.normal(size=(m, 2)); V /= np.linalg.norm(V, axis=1)[:, None]**rng.uniform(.4, 1); V = np.vstack([V, -V])
    V = order(V[ConvexHull(V).vertices]); E1 = np.roll(V, -1, 0)-V; W = np.stack([E1[:, 1], -E1[:, 0]], 1); W /= (W*V).sum(1)[:, None]   # vertices of M°
    V, W = V*2*np.pi/length(V), W*length(V)/(2*np.pi)
    I1, I2 = tan2(V, W), tan2(W, np.roll(V, -1, 0)); J = np.sum(np.linalg.norm(np.roll(V, -1, 0)-V, axis=1)*np.linalg.norm(W, axis=1))-2*np.pi
    worst3 = max(worst3, abs(I1-I2)/I1, abs(I1-J)/I1)
    if 1/np.linalg.norm(W, axis=1).max() < .57: continue
    cnt += 1; worst4 = max(worst4, (length(W)-2*np.pi)/I1)
print('(P3): both sides and int 1/h - 2 pi agree for 20000 polygons, largest relative difference %.1e' % worst3)
print("Lemma 9.4: %d polygons with per = 2 pi and h >= 0.57, largest (per(M°)-2pi)/int(h'/h)^2 = %.4f (< 1)" % (cnt, worst4))
# Lemma 9.8 for K° = zonotope: N = 1/2 sum c_i |<x,u_i>| (nu = sum c_i delta_{u_i}): sum c_i int_{C_{u_i}} rho dt = int (2+|grad log rho|^2)
nt, np_ = 3000, 3000
for m in (3, 4, 7):
    Uu = rng.normal(size=(m, 3)); Uu /= np.linalg.norm(Uu, axis=1)[:, None]; c = rng.uniform(.5, 1.5, m)
    Nf = lambda X: .5*np.abs(X@Uu.T)@c
    left = 0
    for ci, u in zip(c, Uu):
        z = np.eye(3)[np.argmin(np.abs(u))]; e1 = np.cross(u, z); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
        left += ci*np.sum(1/Nf(np.cos(th)[:, None]*e1+np.sin(th)[:, None]*e2))*d
    right = avgN = 0; p = 2*np.pi*(np.arange(np_)+.5)/np_
    for tt in -1+2*(np.arange(nt)+.5)/nt:
        rr = np.sqrt(1-tt*tt); X = np.stack([rr*np.cos(p), rr*np.sin(p), np.full(np_, tt)], 1); S = X@Uu.T; Nx = .5*np.abs(S)@c
        g = .5*(np.sign(S)*c)@Uu-Nx[:, None]*X; right += np.sum(2+(g*g).sum(1)/Nx**2); avgN += Nx.sum()
    right *= 2/nt*2*np.pi/np_; avgN /= nt*np_
    print('Lemma 9.8, zonotope with %d segments: %.6f = %.6f;  nu(S^2) = %.6f, 4 avg N = %.6f' % (m, left, right, c.sum(), 4*avgN))
