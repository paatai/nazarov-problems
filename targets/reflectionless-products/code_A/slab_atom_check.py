"""Independent check of slab_atom.py: field of the computed slab+atom measure by direct paired lattice sums
(Gauss-Jacobi quadrature for the image slabs, midpoint-rule tail correction), no Hurwitz zeta."""
import numpy as np
from scipy.special import roots_jacobi
import slab_atom as sa

beta, l, n = 0.5, 0.2, 6
c, res, pmin, mass = sa.solve(beta, l, n)
u, wts = roots_jacobi(80, beta / 2, beta / 2)
rho_poly = sum(c[j] * u ** (2 * j) for j in range(n + 1))  # rho(l u) = (1-u^2)^{beta/2} * rho_poly
M = 4000


def paired(x, m):  # k(x-m)+k(x+m) for m > |x|
    return (m + x) ** (-beta) - (m - x) ** (-beta)


def tail(x, M):  # sum_{m>M} paired(x,m), midpoint rule
    a = M + 0.5
    return -((a + x) ** (1 - beta) - (a - x) ** (1 - beta)) / (1 - beta)


def field(t):
    own = l ** (1 - beta) * sum(c[j] * sa.self_field(t / l, j, beta) for j in range(n + 1))
    ms = np.arange(1, M + 1)[:, None]
    x = t - l * u[None, :]
    images = l * np.sum(wts * rho_poly * (np.sum(paired(x, ms), axis=0) + tail(x, M)))
    ma = np.arange(0, M + 1)
    # atoms at 1/2+m (m in Z): pair 1/2+m and -1/2-m  -> k(t-1/2-m)+k(t+1/2+m)
    atoms = np.sum((t + 0.5 + ma) ** (-beta) - (0.5 + ma - t) ** (-beta))
    a = M + 1.0
    atoms += -((a + t) ** (1 - beta) - (a - t) ** (1 - beta)) / (1 - beta)  # tail m>M, nodes at m+1/2, midpoint M+1
    return own + images + atoms


for t in (0.0, 0.02, 0.1, 0.18, 0.199):
    print(f"t={t:6.3f}  field = {field(t): .3e}")
print("scale: |atom field| at t=0.18 is about", abs(sa.phi_full(0.18 - 0.5, beta)))
