# Curated by Paata Ivanisvili
# Algebra used for Theorem C.  For three points put a = x-y, b = y-w, c = w-x.
# (1) sum over the 6 permutations of k(x1-x2) conj(k(x1-x3)) = |k(a)|^2+|k(b)|^2+|k(c)|^2-|k(a)+k(b)+k(c)|^2 for odd k;
# (2) for k = 1/z this is the squared Menger curvature; for K = conj(z)/z^2 it is S_K; sum over permutations of K(x1-x2)/(x1-x3) = 0;
# (3) S_K >= S_C if the angle between the shortest and the longest side is at most arctan(1/2); |S_K| L^2 bounded.
import numpy as np
from itertools import permutations
rng = np.random.default_rng(2); n = 400000
K = lambda z: np.conj(z) / z**2
k1 = lambda z: 1 / z
P = rng.normal(size=(3, n)) + 1j * rng.normal(size=(3, n)); P[1] = P[0] + (P[1] - P[0]) * 10**rng.uniform(-3, 0, n)
a, b, c = P[0] - P[1], P[1] - P[2], P[2] - P[0]
def S(k): return abs(k(a))**2 + abs(k(b))**2 + abs(k(c))**2 - abs(k(a) + k(b) + k(c))**2
L = np.max(abs(np.array([a, b, c])), axis=0)
for name, k in (("1/z", k1), ("K", K)):
    T = sum(k(P[p[0]] - P[p[1]]) * np.conj(k(P[p[0]] - P[p[2]])) for p in permutations(range(3)))
    print("permutation sum for %s: max error * (short side)^2 = %.1e" % (name, np.max(abs(T - S(k)) * np.min(abs(np.array([a, b, c])), axis=0)**2)))
Z = sum(K(P[p[0]] - P[p[1]]) / (P[p[0]] - P[p[2]]) for p in permutations(range(3)))
print("sum of K(x1-x2)/(x1-x3): max * (short side)^2 = %.1e" % np.max(abs(Z) * np.min(abs(np.array([a, b, c])), axis=0)**2))
area = abs((np.conj(a) * b).imag) / 2; curv = 4 * area / (abs(a) * abs(b) * abs(c))
print("S_{1/z} = c^2: max relative error (far from flat) %.1e" % np.max((abs(S(k1) - curv**2) / curv**2)[(curv * L > .1) & (abs(a) / L > .01)]))
s = np.array([a, b, c]); i0 = np.argmin(abs(s), axis=0); i1 = np.argmax(abs(s), axis=0); q = s[i0, range(n)] / s[i1, range(n)]
ang = np.arctan2(abs(q.imag), abs(q.real)); ok = (ang <= np.arctan(.5)) & (abs(q) > .003) & (ang > .01)
print("min of S_K/S_C over angle <= arctan(1/2): %.4f (limit 7 for flat triples); min over all: %.4f; max |S_K| L^2 = %.2f" % (np.min((S(K) / curv**2)[ok]), np.min((S(K) / curv**2)[abs(q) > .003]), np.max(abs(S(K)) * L**2)))
