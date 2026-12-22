# Curated by Paata Ivanisvili
"""Hostile audit A3, L = B^2+B^2, perturbations with O(2)xO(2) symmetry, vectors off the two planes, first order.
A vector with components of length (1, e^tau) is mapped to vectors with lengths |c1 c2| (1, e^(tau+xi)), xi = log|c3 c4| - log|c1 c2|, c_i = cosines of independent uniform angles, total factor 4 c_L/(E|c|)^2.
So the first-order equation is mu * k = c_L mu on the line. Symbol on the real axis: 4 c_L (E|c|^(1-s) E|c|^s/E|c|)^2. Positive solutions are superpositions of exponentials with symbol c_L (Choquet-Deny)."""
import math
import numpy as np
from exact_r4 import star
E = lambda s: math.gamma((s+1)/2)/(math.sqrt(math.pi)*math.gamma(s/2+1))      # E|cos|^s
f = lambda s: 4*(E(1-s)*E(s)/E(1))**2
s = np.linspace(-.9, 1.9, 2801); v = np.array([f(x) for x in s]); print('symbol/c_L: s=0: %.4f, minimum on (-0.9,1.9): %.4f at s=%.3f' % (f(0), v.min(), s[v.argmin()]))
rng = np.random.default_rng(4); n = 2_000_000; c = np.abs(np.cos(rng.uniform(0, 2*math.pi, (4, n)))); q = 2/math.pi
print('G/(c_L Phi):', ' '.join('tau=%g: %.4f' % (t, 4/q**2*np.minimum(c[0]*c[1], math.exp(t)*c[2]*c[3]).mean()/min(1, math.exp(t))) for t in (-8, -2, -1, 0, 1, 2, 8)))
# the same from the definition of the operator (9 places, c_L = 16|L|^2, nu = uniform measure of mass 1 on each circle)
def circ(b, k): t = rng.uniform(0, 2*math.pi, k); z = np.zeros((k, 4)); z[:, 2*b], z[:, 2*b+1] = np.cos(t), np.sin(t); return z
vol = math.pi*q**2; cL = 16*(vol**2)**2; m = 40000; gam = 8/6
import itertools
for t in (-1., 0.):
    w = np.array([1, 0, math.exp(t), 0]); tot = 0.
    for a in itertools.product((0, 1), repeat=8):
        V = [np.tile(w, (m, 1))]+[circ(b, m) for b in a]; N = np.stack([star(np.stack(V[3*i:3*i+3], 1)) for i in range(3)], 1); T = star(N)
        tot += np.minimum(np.hypot(T[:, 0], T[:, 1]), np.hypot(T[:, 2], T[:, 3])).mean()
    print('tau=%g: from the definition %.4f' % (t, gam**4*9*tot/(cL*min(1, math.exp(t)))))
