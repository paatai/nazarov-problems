# Curated by Paata Ivanisvili
"""Independent numerical test of Lemma 3.2 and of the identity of Theorem 4 on curved arcs (evidence only, no proof uses it).
Arcs w = c + e^{i a}(t + i k t^2), t = s cos(theta). Principal values: midpoint rule in theta, evaluated half-way between the nodes
(spectrally accurate for densities with inverse square root singularities at the end points)."""
import numpy as np
rng = np.random.default_rng(5)
arcs = [(-2.2 + 0.1j, 0.2, 0.35, 0.9), (0.3 - 0.2j, -0.3, -0.25, 0.8), (2.6 + 0.4j, 0.5, 0.3, 0.7)]   # centre, angle, bend, half length
N = 400
th = (np.arange(N) + .5) * np.pi / N          # nodes
ph = np.arange(1, N) * np.pi / N              # evaluation points
def w(a, t): c, al, k, s = a; x = s * np.cos(t); return c + np.exp(1j * al) * (x + 1j * k * x * x)
def dw(a, t): c, al, k, s = a; x = s * np.cos(t); return np.exp(1j * al) * (1 + 2j * k * x) * s * np.sin(t)   # |dtheta| element, orientation of increasing x
ends = [(w(a, np.pi), w(a, 0.0)) for a in arcs]                     # a_i (x=-s), b_i (x=+s)
def rho_plus_all():
    """boundary value of rho from the left side, by continuation from a point far away along a path that stays off the arcs"""
    out = []
    for i, a in enumerate(arcs):
        out.append(rho(w(a, th) + 1e-9j * np.exp(1j * a[1]) * (1 + 2j * a[2] * a[3] * np.cos(th))))
    return out
def root_arc(z, a):
    """((z-a_i)(z-b_i))^{1/2}, holomorphic off the curved arc, ~ z at infinity: product over small pieces of the arc of ((z-p)/(z-q))^{1/2}"""
    ts = np.linspace(np.pi, 0, 4001); p = w(a, ts); z = np.asarray(z, complex)
    L = np.zeros(z.shape, complex)
    for u, v in zip(p[:-1], p[1:]): L += np.log((z - u) / (z - v))  # principal logarithm: cut = segment [u,v]
    return (z - p[-1]) * np.exp(L / 2)
def rho(z): return np.prod([root_arc(z, a) for a in arcs], axis=0)
RP = rho_plus_all()
def pv(dens, i, k):                             # principal value at w(arcs[i], ph[k]) of the measure dens dw on all arcs
    x = w(arcs[i], ph[k]); return sum(np.sum(dens[j] * dw(arcs[j], th) / (x - w(arcs[j], th))) for j in range(3)) * np.pi / N
def off(dens, z): return sum(np.sum(dens[j] * dw(arcs[j], th) / (z - w(arcs[j], th))) for j in range(3)) * np.pi / N
ks = [20, 90, 200, 333]
# (E1): P/rho, deg P = 2
P = np.poly1d(rng.normal(size=3) + 1j * rng.normal(size=3))
d1 = [1j / np.pi * P(w(a, th)) / r for a, r in zip(arcs, RP)]
print('E1  max |p.v.| on the arcs        :', max(abs(pv(d1, i, k)) for i in range(3) for k in ks))
z0 = np.array([0.7 + 1.9j, -3.4 - 1.1j]); print('E1  |C nu - P/rho| at two points   :', [abs(off(d1, z) - P(z) / rho(np.array([z]))[0]) for z in z0])
# Lemma 3.2(d)
a0 = 1.1 + 1.3j; ra = rho(np.array([a0]))[0]
d2 = [1j / np.pi * ra / (r * (w(a, th) - a0)) for a, r in zip(arcs, RP)]
print('(d) max |p.v. of sigma_a|          :', max(abs(pv(d2, i, k) + 1 / (w(arcs[i], ph[k]) - a0)) for i in range(3) for k in ks))
# Lemma 3.2(c): h = -pi^-2 rho_+^{-1} C(rho_+ r), then C(h) = r. r smooth; C(rho_+ r) is needed at the nodes: use the odd/even trick with a second grid
def r_(z): return np.exp(0.3 * z) + 0.2j * z * z
M = N                                            # density u = rho_+ r on grid th; evaluate C(u) on the shifted grid ph, then h on ph
def rho_plus_at(i, t): return rho(w(arcs[i], t) + 1e-9j * np.exp(1j * arcs[i][1]) * (1 + 2j * arcs[i][2] * arcs[i][3] * np.cos(t)))
u = [RP[i] * r_(w(arcs[i], th)) for i in range(3)]
h_ph = []
for i in range(3):
    Cu = np.array([pv(u, i, k) for k in range(N - 1)]); h_ph.append(-Cu / np.pi ** 2 / rho_plus_at(i, ph))
def pv2(i, t0):                                  # principal value at theta = t0 in the grid th, density on ph (the end points theta=0,pi: density*dw has finite limits, extrapolated)
    x = w(arcs[i], t0); tot = 0
    for j in range(3):
        F = h_ph[j] * dw(arcs[j], ph)
        F0 = 3 * F[0] - 3 * F[1] + F[2]; F1 = 3 * F[-1] - 3 * F[-2] + F[-3]
        tot += np.sum(F / (x - w(arcs[j], ph))) + .5 * F0 / (x - w(arcs[j], 0.0)) + .5 * F1 / (x - w(arcs[j], np.pi))
    return tot * np.pi / N
print('(c) max |C(h) - r|                 :', max(abs(pv2(i, th[k]) - r_(w(arcs[i], th[k]))) for i in range(3) for k in ks))
# Theorem 4: s = exp(b/2) = prod((z-a_i)/(z-b_i))^{1/2}, G = P/prod(z-a_i), density g = (1/pi) exp(b_pv/2) G
def bpv(i, k):
    x = w(arcs[i], ph[k]); tot = 0               # p.v. int dw/(x-w) = sum of logs; on the own arc the mean of the two sides
    for j, a in enumerate(arcs):
        A, B = ends[j]
        if j == i:
            nrm = 1j * np.exp(1j * a[1]) * (1 + 2j * a[2] * a[3] * np.cos(ph[k])); e = 1e-7
            def lg(z):
                p = w(a, np.linspace(np.pi, 0, 4001)); return np.sum(np.log((z - p[:-1]) / (z - p[1:])))
            tot += (lg(x + e * nrm) + lg(x - e * nrm)) / 2
        else:
            p = w(a, np.linspace(np.pi, 0, 4001)); tot += np.sum(np.log((x - p[:-1]) / (x - p[1:])))
    return tot
err = 0
for i in range(3):
    for k in ks:
        x = w(arcs[i], ph[k]); G = P(x) / np.prod([x - A for A, B in ends]); g4 = np.exp(bpv(i, k) / 2) * G / np.pi
        g1 = 1j / np.pi * P(x) / rho_plus_at(i, np.array([ph[k]]))[0]; err = max(err, abs(g4 - g1) / abs(g1))
print('Thm 4 relative error of the density:', err)
