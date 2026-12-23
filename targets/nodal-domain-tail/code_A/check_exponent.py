# Curated by Paata Ivanisvili
# Numerical checks for constructor_A.md (evidence only, not used in the proof):
# 1. eta = 3-w, w^2-w = 3+sqrt5;  2. top eigenvalue of the 6-state matrix of Section 9 equals -eta;
# 3. the martingale identity of Lemma 4.1(c) for the explicit function H, by quadrature.
import numpy as np
from math import sqrt
from numpy.polynomial.legendre import leggauss

eta = (5 - sqrt(13 + 4*sqrt(5)))/2
w = 3 - eta
s = 6 - eta
print("eta =", eta, " eta/(2-eta) =", eta/(2-eta), " w^2-w-3-sqrt5 =", w*w - w - 3 - sqrt(5))

# states (i,j): i blocked column ends, j blocked row ends; order (0,0),(1,0),(2,0),(0,1),(1,1),(2,1); (2,2) = dead
A = np.array([[-1, 1, 0, 0, 0, 0],
              [0, -2, 2, 0, 0, 0],
              [1, 1, -3, 0, 0, 1],
              [1, 0, 0, -2, 1, 0],
              [0, 1, 0, 0, -3, 2],
              [0, 0, 0, 1, 1, -4]], float)
print("top eigenvalue of A =", max(np.linalg.eigvals(A).real))
print("roots of x^4-10x^3+31x^2-30x+4:", np.sort(np.roots([1, -10, 31, -30, 4]).real))

x, wt = leggauss(80)
x = (x + 1)/2
wt = wt/2
p = x**2/(1 - x)**6
dp = (2*x/(1 - x)**6 + 6*x**2/(1 - x)**7)*wt

def H(su, sv, U, V):
    S = U + V
    P, Q = np.meshgrid(p, p, indexing="ij")
    Up, Vp = U + S*P, V + S*Q
    f = ((U + Vp)**2*(V + Up)**2 - (su + Vp)**2*(sv + Up)**2)*(Up + Vp)**(-s)
    return (f*np.outer(dp, dp)).sum()*S*S

def step(su, sv, U, V):
    z, dz = U + (U + V)*p, (U + V)*dp
    dens = 2*(z + sv)*(V - sv)/(z + V)**3
    atom = ((U + sv)/(U + V))**2
    return atom*H(su, V, U, V) + sum(d*g*H(su, V, t, V) for d, g, t in zip(dz, dens, z))

for st in [(0, 0, 1, 1), (0.3, 0.2, 1.0, 0.7), (0.5, 0.0, 0.5, 2.0), (1, 0.4, 3.0, 1.0)]:
    print(st, " H =", H(*st), "  E H(next) =", step(*st))
