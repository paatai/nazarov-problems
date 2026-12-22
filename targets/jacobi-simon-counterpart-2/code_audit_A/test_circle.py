"""(g) Theorem 3: Geronimus relation (8.1), density relation, formula for Lambda_A, identities (8.3), (8.4)."""
import numpy as np
from scipy import integrate
from numpy.polynomial import polynomial as P
from jacobi_lib import *

rng = np.random.default_rng(3)
M = 7
alpha = 0.8 * rng.uniform(-1, 1, M)
al = lambda n: -1.0 if n == -1 else (alpha[n] if n < M else 0.0)
p = np.array([1.0] + [np.sqrt((1 - al(n - 1)) * (1 + al(n))) for n in range(M + 3)])  # p[n+1]
n = M + 2


def w(phi):
    """density of nu_1 with respect to d phi/2 pi: Bernstein-Szego, 1/|phi_M|^2"""
    z = np.exp(1j * phi)
    f, fs = 1.0 + 0j, 1.0 + 0j
    for j in range(M):
        r = np.sqrt(1 - alpha[j] ** 2)
        f, fs = (z * f - alpha[j] * fs) / r, (fs - alpha[j] * z * f) / r
    return 1 / abs(f) ** 2


def sigma_ac(theta):
    """density of the spectral measure of J at 2 cos theta, from the Jost function"""
    z, zeta = 2 * np.cos(theta), np.exp(1j * theta)
    Pm, Pc = 0.0, 1.0
    for k in range(n):
        pk = p[k] if k >= 1 else 0.0
        Pm, Pc = Pc, (z * Pc - pk * Pm) / p[k + 1]
    D = p[n] * Pc - zeta * Pm            # p[n] = 1 here
    return np.sin(theta) / (np.pi * abs(D) ** 2) * 1.0


print('p far out =', p[-1], '(must be 1)')
print('v(theta) = 2 pi sin(theta) sigma_ac(2 cos theta) against w(2 theta):')
for th in (0.3, 0.9, 1.4, 2.2, 2.9):
    print(f'  {2 * np.pi * np.sin(th) * sigma_ac(th):.12f} {w(2 * th):.12f}')
print('total mass of sigma_ac:', integrate.quad(lambda t: sigma_ac(t) * 2 * np.sin(t), 0, np.pi)[0])
A = weight([(0, 4)])
lam = integrate.quad(lambda t: np.log(2 * np.sin(t) ** 2 / w(2 * t)) * (2 * np.cos(t)) ** 4 * 4 * np.sin(t) ** 2, 0, np.pi, limit=400, epsabs=1e-12)[0] / (2 * np.pi)
L = 60
pp = np.ones(L); pp[:len(p)] = p
Phi, a0 = Phi_and_a0(A)
d = diag_poly(Phi, pp, np.zeros(L)) - diag_poly(Phi, np.ones(L), np.zeros(L))
print('Lambda_A from w and from the coefficients:', lam, -a0 * np.log(pp[1:]).sum() + d[:40].sum())
print('weight identity 64 cos^4 sin^2 = 8 (1+cos 2t)^2 (1-cos 2t):', max(abs(64 * np.cos(t) ** 4 * np.sin(t) ** 2 - 8 * (1 + np.cos(2 * t)) ** 2 * (1 - np.cos(2 * t))) for t in np.linspace(0, 3, 50)))
# (8.3), (8.4) for a small random real sequence alpha
a = 0.05 * rng.uniform(-1, 1, 400)
g, dd = (a[1:] + a[:-1]) / 2, (a[1:] - a[:-1]) / 2                       # g[n-1] = g_n, n >= 1
t = np.sqrt((1 - a[:-1]) * (1 + a[1:])) - 1                              # t_{n+1}
print('(d_n - t_{n+1})(2 + d_n + t_{n+1}) = g_n^2, error', np.max(np.abs((dd - t) * (2 + dd + t) - g ** 2)))
print('g_{n+1} - g_n = d_n + d_{n+1}, error', np.max(np.abs(g[1:] - g[:-1] - dd[1:] - dd[:-1])))
eps = 2 * (dd - t) / g ** 2 - 1
print('sup |eps_n| for |alpha| <= 0.05:', np.max(np.abs(eps)))
f = t[:-2] + 2 * t[1:-1] + t[2:]
rhs = f + 0.5 * ((1 + eps[:-2]) * g[:-2] ** 2 + 2 * (1 + eps[1:-1]) * g[1:-1] ** 2 + (1 + eps[2:]) * g[2:] ** 2)
print('(8.4), error', np.max(np.abs(g[2:] - g[:-2] - rhs)))
