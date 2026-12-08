"""Finite-n zero of the k=1 background F_{n,1}(sin^2(c/2n)) and rim values of b = -2|Im zeta_1^k| F_{n,k}(xi)."""
from mpmath import mp, mpf, hyp2f1, sin, findroot, pi, besseljzero, tan
mp.dps = 30
for k, n in [(1, 600), (1, 2000), (2, 600), (2, 2000)]:
    F = lambda c: hyp2f1(-n, n + 1, 1 + k, sin(c / (2 * n)) ** 2)
    j = besseljzero(k, 1)
    c0 = findroot(F, j)
    print(f"k={k} n={n}: zero of F_(n,k)(sin^2(c/2n)) at c = {c0}  (j_(k,1) = {j}, n j/(n+1/2) = {n*j/(n+mpf(1)/2)})")
for k, n, c in [(1, 600, '3.82'), (1, 2000, '3.83'), (1, 2000, '3.82')]:
    c = mpf(c)
    xi = sin(c / (2 * n)) ** 2
    Fv = hyp2f1(-n, n + 1, 1 + k, xi)
    rho = 3
    print(f"k={k} n={n} c={c}: F = {Fv}; rim b from {-2*(pi/2)*Fv} (strip edge) to {-2*rho*Fv} (|Im zeta|=rho)")
