# Curated by Paata Ivanisvili
# Constants and small-degree values used in constructor_A.md (elementary checks; no proof depends on them except the
# strict inequality pi*j1/2 + j2 - j1 > 2*pi, which has a margin of 0.6).
import numpy as np
from scipy.special import jn_zeros, jv, gammaln
from scipy.optimize import brentq
from scipy.ndimage import label
from math import pi, sin, sqrt, exp

j1, j2 = jn_zeros(0, 2)
print("j1 = %.10f, j2 = %.10f, 1/j1 = %.10f, 4/j1^2 = %.10f, 2/j1 = %.6f" % (j1, j2, 1/j1, 4/j1**2, 2/j1))
print("pi*j1/2 + (j2-j1) = %.6f,  2*pi = %.6f,  quotient 2*pi/(...) = %.4f" % (pi*j1/2 + j2 - j1, 2*pi, 2*pi/(pi*j1/2 + j2 - j1)))

print("\nn, n/sin(theta_n), bound for N (parity used), max number of nodal domains of Y_{n,m}")
for n in range(1, 13):
    x = np.polynomial.legendre.leggauss(n)[0].max()
    s = sqrt(1 - x*x)
    b = n/s if n % 2 == 0 else 1 + (n - 1)/s
    m = int(np.floor(b + 1e-9)); m -= (m - n) % 2
    dom = n*(n + 2)//2 if n % 2 == 0 else (n + 1)**2//2
    print("%3d  %10.4f  %10.4f  %5d  %5d" % (n, n/s, b, m, dom))

print("\nDimension d, constant for components j^{-(d-1)}, constant for domains |S^d|/(omega_d j^d), quotient")
for d in range(2, 15):
    nu = d/2 - 1
    g = np.linspace(max(0.5, nu), nu + 12, 4000)
    v = jv(nu, g); k = np.where(v[:-1]*v[1:] < 0)[0][0]
    j = brentq(lambda t: jv(nu, t), g[k], g[k+1])
    q = j*exp(gammaln((d + 1)/2) - gammaln(d/2 + 1))/(2*sqrt(pi))
    print("%3d  j=%.5f  %.4e  %.4e  %.4f" % (d, j, j**(-(d-1)), j**(-(d-1))/q, q))

# n = 4: f = P_4^2 cos 2phi - eps sin^4 cos 4phi + delta P_4 has 6 nodal components
def count(f, M=1200):
    th = (np.arange(M) + 0.5)*pi/M; ph = np.arange(2*M)*pi/M
    T, P = np.meshgrid(th, ph, indexing='ij'); v = f(T, P)
    def comp(mask, st):
        lab, n = label(mask, structure=st)
        p = list(range(n + 1))
        def find(a):
            while p[a] != a: a = p[a]
            return a
        for a, b in set(zip(lab[:, 0], lab[:, -1])):
            if a and b:
                a, b = find(a), find(b)
                if a != b: p[a] = b
        for row in (lab[0], lab[-1]):          # the poles: one value of f there
            r = [find(a) for a in set(row) if a]
            for a in r[1:]: p[find(a)] = find(r[0])
        return len({find(a) for a in range(1, n + 1)})
    return comp(v > 0, None) + comp(v < 0, None)   # number of nodal domains (4-neighbour rule)
P4 = lambda x: (35*x**4 - 30*x**2 + 3)/8
f4 = lambda t, p: np.sin(t)**2*(7*np.cos(t)**2 - 1)*np.cos(2*p) - 0.05*np.sin(t)**4*np.cos(4*p) + 0.004*P4(np.cos(t))
D = count(f4)
print("\nn = 4: nodal domains %d, components N = D - 1 = %d" % (D, D - 1))
