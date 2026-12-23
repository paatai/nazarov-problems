# Curated by Paata Ivanisvili
"""Hostile audit A, N054, second target: numerical checks of the auditor's supplements (evidence only).

S3: the formula of Theorem 5(i) for an unbounded set of finite length, E = union of [k, k+4^-k], k = 0,...,K-1 (K -> infinity).
S2: a solution that has an atom and an absolutely continuous part: nu = m*delta_0 + g dx on [-b,-a] u [a,b], C nu(z) = c*(z^2-e)/(z*sqrt((z^2-a^2)(z^2-b^2)))
    with real e in the gap; the principal value vanishes on E and, by symmetry, at the atom.
"""
import numpy as np

x0, w0 = np.polynomial.legendre.leggauss(200)
th = np.pi / 2 * x0
wt = np.pi / 2 * w0 * np.cos(th)


def nodes(a, b):
    """offsets from both ends are kept separately, to avoid cancellation"""
    h = (b - a) / 2
    return h * (1 + np.sin(th)), h * (1 - np.sin(th)), h * wt


for K in (3, 6, 12, 20):
    I = [(float(k), 4.0 ** (-k)) for k in range(K)]
    mass, val = 0.0, {}
    zs = [.5 + .4j, 3.3 - .7j, -2 + .1j]
    C = np.zeros(3, complex)
    for i, (a, L) in enumerate(I):
        la, lb, w = nodes(0, L)
        h = np.log(la) - np.log(lb)
        for j, (c, M) in enumerate(I):
            if j != i:
                h += np.log1p(M / (a - c + la - M))        # log((t-c)/(t-c-M))
        g = 2 / np.pi * np.cosh(h / 2)
        mass += np.sum(w * g)
        C += np.array([np.sum(w * g / (z - a - la)) for z in zs])
    B = np.array([sum(np.log(1 + M / (z - c - M)) for c, M in I) for z in zs])
    print(f'S3: K={K:2d}: |E| = {sum(M for _, M in I):.10f}, nu_E(R) = {mass:.10f}, max |Cnu_E - 2 sinh(b/2)| = {np.max(abs(C - 2 * np.sinh(B / 2))):.1e}')

# S2
a, b, e = 1.0, 2.0, 0.4
la, lb, w = nodes(a, b)
t = a + la
# boundary values: with s(z) = sqrt((z^2-a^2)(z^2-b^2)) ~ z^2 at infinity the density on (a,b) is |t^2-e|/(pi*t*sqrt((t^2-a^2)(b^2-t^2)))
g = (t ** 2 - e) / (np.pi * t * np.sqrt(la * (t + a) * lb * (t + b)))
s0 = a * b                                  # value of s at 0: s(0) = -ab for this branch
m = (-e) / (-s0)
F = lambda z: (z ** 2 - e) / (z * z ** 2 * np.sqrt(1 - a ** 2 / z ** 2) * np.sqrt(1 - b ** 2 / z ** 2))
err = 0
for z in (2.5 + .5j, -1.4 + .8j, .1 - 1.5j, -3 - .2j):
    C = m / z + np.sum(w * g / (z - t)) + np.sum(w * g / (z + t))
    err = max(err, abs(C - F(z)))
print(f'S2: atom of mass {m:.3f} at 0; density positive: {bool(np.all(g > 0))}; |Cnu - formula| <= {err:.1e}')
for x in (1.2, 1.5, 1.83):
    gx = (x ** 2 - e) / (np.pi * x * np.sqrt((x ** 2 - a ** 2) * (b ** 2 - x ** 2)))
    pv = m / x + np.sum(w * (g - gx) / (x - t)) + gx * np.log((x - a) / (b - x)) + np.sum(w * g / (x + t))
    print(f'    principal value at {x}: {pv:.1e} (density {gx:.3f})')
print('    principal value at the atom 0: 0 by symmetry')
