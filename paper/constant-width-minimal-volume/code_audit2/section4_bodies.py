"""Lemma 4.1 for true bodies in high dimension (evidence only): K = M_n, origin moved to the centre z = (sqrt2/n)(1,...,1) of the smallest ball, and the ball; also Remark 4.4(2)."""
import numpy as np
from math import sqrt
rng = np.random.default_rng(3); r2 = sqrt(2)
def F2(v):                                                    # F_{M_n}(v)^2 near M_n (|v_+| <= sqrt2+|v_-|, both parts not 0)
    a, b = np.linalg.norm(np.maximum(v, 0)), np.linalg.norm(np.maximum(-v, 0)); assert a <= r2+b; return a*a+(b+r2)**2
def p(u):
    a, b = np.linalg.norm(np.maximum(u, 0)), np.linalg.norm(np.maximum(-u, 0)); return r2*np.maximum(u, 0)/a if a >= b else 2*u+r2*np.maximum(-u, 0)/b
print('   n   share of u with h(u) >= 0.99   largest F_K(S(u)) for these u (must be <= 2)   mean and spread of the distance to the boundary in the direction u, from the centre of the smallest ball')
for n in (50, 500, 5000, 50000):
    z = np.full(n, r2/n); m = 0; w = 0; rho = []
    for _ in range(3000 if n < 5000 else 400):
        u = rng.normal(size=n); u /= np.linalg.norm(u); q = p(u)-z; h = q@u
        if h >= .99: m += 1; w = max(w, F2(.56*u+.28*q+z))
        lo, hi = 0., 2.
        for _ in range(40): t = (lo+hi)/2; lo, hi = (t, hi) if F2(z+t*u) <= 4 else (lo, t)
        rho.append(lo)
    print('%6d   %.3f   %.5f   %.5f +- %.5f  (sqrt3-1 = %.5f)' % (n, m/len(rho), sqrt(w), np.mean(rho), np.std(rho), sqrt(3)-1))
