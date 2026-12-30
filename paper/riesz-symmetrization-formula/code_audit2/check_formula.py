# Curated by Paata Ivanisvili
# Numerical check of the note "An exact symmetrization formula for Riesz kernels": Theorem 1.1, Corollaries 1.2 and 1.3. Evidence only.
# The ideal triangle is cut into three congruent parts; F = {0<u<1, |w|>1, |w-1|>1} is the part at the vertex infinity, and the maps
# gamma, gamma^2 carry it to the other two with (x,y) -> (y,y-x) -> (x-y,x). With t = 1/v the area is du dt.
import numpy as np
from math import gamma
rng = np.random.default_rng(4)
G, W = np.polynomial.legendre.leggauss(80); G, W = (G + 1)/2, W/2
U = np.concatenate([G/2, .5 + G/2]); WU = np.concatenate([W, W])/2; T0 = 1/np.sqrt(1 - np.minimum(U, 1 - U)**2)
P = 6; T = T0[:, None]*G[None, :]**P; WT = WU[:, None]*T0[:, None]*P*G[None, :]**(P - 1)*W[None, :]          # t = T0 g^6 smooths t^s at 0
def parts(x, y, s):                                 # (integral of A^2 N^(-s-2), integral of N^(-s)) over the ideal triangle
    A2 = (x @ x)*(y @ y) - (x @ y)**2; a = b = 0
    for p, q in ((x, y), (y, y - x), (x - y, x)):
        N = ((U[:, None]*p - q)**2).sum(1)[:, None]*T + (p @ p)/T; a += (WT*N**(-s - 2)).sum(); b += (WT*N**(-s)).sum()
    return A2*a, b
K = lambda z, s: z*np.linalg.norm(z)**(-s - 1)
p = lambda x, y, s: K(x, s) @ K(y, s) + K(x, s) @ K(x - y, s) + K(y, s) @ K(y - x, s)
c = lambda s: gamma((s + 1)/2)**2/(2*gamma(s + 1))
worst = {}; lo = {}; hi = {}
for s in (.1, .3, .5, .8, .95, 1., 1.2, 1.5, 2., 3., 4.7):
    e = 0; r = []
    for _ in range(300):
        d = rng.integers(1, 7); x = rng.normal(size=d); y = rng.normal(size=d) if rng.random() < .6 else x*rng.normal() + 1e-2*rng.normal(size=d)*(rng.random() < .5)
        S = [np.linalg.norm(v) for v in (x, y, x - y)]
        if min(S) < .03*max(S): continue
        a, b = parts(x, y, s); R = (4*(s + 1)*a - (s - 1)*b)/(2*c(s)); q = p(x, y, s); e = max(e, abs(R - q)/((a*4*(s + 1) + abs(s - 1)*b)/(2*c(s)) + 1e-3*max(S)**(-2*s)))
        if s < 1: r += [q*max(S)**(2*s)]; assert (1 - s)/(2*c(s))*b <= q*(1 + 1e-9) and q <= b/c(s)*(1 + 1e-9)
        if s == 1 and a > 1e-6*max(S)**-2: assert abs(a/((x @ x)*(y @ y) - (x @ y)**2)*4*(S[0]*S[1]*S[2])**2 - 1) < 1e-7
    worst[s] = e
    if s < 1: lo[s], hi[s] = min(r), max(r)
print('Theorem 1.1, d = 1..6, about 300 triples for each s (also collinear and nearly collinear ones); largest relative error:')
print('  ' + ', '.join('s=%.2f: %.0e' % kv for kv in worst.items()))
print('Corollary 1.2 (a) and both inequalities p_s >= (1-s) I_s/(2 c_s), p_s <= I_s/c_s hold in all cases. p_s L^(2s) for s < 1 lies in')
print('  ' + ', '.join('s=%.2f: [%.3f, %.3f] (2-2^s = %.3f, 2^(1+s) = %.3f)' % (s, lo[s], hi[s], 2 - 2**s, 2**(1 + s)) for s in lo))
# Corollary 1.3. (1) The estimate I_s <= C L^(-s-1) l^(1-s) of its proof, l and L the smallest and the largest side.
for s in (1.05, 1.5, 2.5):
    r = []
    for _ in range(1500):
        d = 3; x = rng.normal(size=d); y = x*(1 if rng.random() < .5 else 0) + rng.normal(size=d)*10**rng.uniform(-3, 0); S = [np.linalg.norm(v) for v in (x, y, x - y)]
        r.append(parts(x, y, s)[1]*max(S)**(s + 1)*min(S)**(s - 1))
    print('Corollary 1.3, s = %.2f: I_s L^(s+1) l^(s-1) in [%.3f, %.3f] for l/L down to 1e-3' % (s, min(r), max(r)))
# (2) The factor 1/3: d = 3, s = 1.2, mu uniform on the unit ball (probability). R mu is radial and computed by a one-dimensional integral.
s = 1.2; g, wg = np.polynomial.legendre.leggauss(400); g, wg = (g + 1)/2, wg/2
def pot(q):                                         # integral of |x-y|^(1-s) d mu(y), |x| = q
    tot = 0
    for lo_, hi_ in ((0, q), (q, 1)): r = lo_ + (hi_ - lo_)*g; tot += (wg*(hi_ - lo_)*1.5*r/(q*(3 - s))*((q + r)**(3 - s) - np.abs(q - r)**(3 - s))).sum()
    return tot
h = 1e-4; q = h*2 + (1 - 4*h)*g; F = np.array([(pot(v + h) - pot(v - h))/(2*h)/(1 - s) for v in q]); exact = 3*((1 - 4*h)*wg*3*q**2*F**2).sum()
n = 4000000; Z = rng.normal(size=(3, n, 3)); Z = Z/np.linalg.norm(Z, axis=2)[:, :, None]*rng.random((3, n, 1))**(1/3); x, y = Z[0] - Z[2], Z[1] - Z[2]
KK = lambda z: z*np.linalg.norm(z, axis=1)[:, None]**(-s - 1); v = (KK(x)*KK(y)).sum(1) + (KK(x)*KK(x - y)).sum(1) + (KK(y)*KK(y - x)).sum(1)
print('Corollary 1.3, unit ball in R^3, s = 1.2: 3 int |R mu|^2 d mu = %.4f (radial integral), mean of p_s = %.4f +- %.4f (4e6 random triples)' % (exact, v.mean(), v.std()/n**.5))
