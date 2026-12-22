# Curated by Paata Ivanisvili
"""Hostile audit A, N054, second target: the explicit solutions of Theorem 5 (evidence only; own quadrature, no code of the constructor).

E = union of arcs zeta([a_j,b_j]) of a curve; b(z) = int_E dw/(z-w); dnu_E = (2/pi) cosh(b_pv/2) dw on E.
Checked: (1) Cnu_E(z) = 2 sinh(b(z)/2) off the curve; (2) the principal value of the Cauchy transform of nu_E is 0 on E;
(3) on the line: nu_E > 0 and nu_E(R) = |E|; (4) sets that approximate a fat Cantor set: int cosh(h/2)^p stays bounded for p<2;
(5) outside the hypotheses: large slope, a union of two crossing segments, a full circle (there the formula gives the zero measure);
(6) Theorem 4 on an example that is not a solution: the two one-sided limits of (C nu)^2 differ.
"""
import numpy as np

rng = np.random.default_rng(7)
GL = np.polynomial.legendre.leggauss(400)


def arcs_nodes(I, n=400):
    """nodes t and weights for each interval with t = mid + half*sin(theta): removes |t-a|^(-1/2)"""
    x, w = GL if n == 400 else np.polynomial.legendre.leggauss(n)
    out = []
    for a, b in I:
        th = np.pi / 2 * x
        out.append(((a + b) / 2 + (b - a) / 2 * np.sin(th), np.pi / 2 * w * (b - a) / 2 * np.cos(th)))
    return out


def b_off(z, I, zeta, dz):
    return sum(np.sum(w * dz(t) / (z - zeta(t))) for t, w in arcs_nodes(I))


def b_pv(x, I, zeta, dz):
    """principal value at zeta(x): subtract 1/(x-t) (the difference is smooth) and add the logarithms"""
    s = 0.0
    for (a, b), (t, w) in zip(I, arcs_nodes(I)):
        d = x - t
        near = np.abs(d) < 1e-7
        q = np.where(near, 0, dz(t) / np.where(near, 1, zeta(x) - zeta(t)) - 1 / np.where(near, 1, d))
        s += np.sum(w * q) + np.log(np.abs((x - a) / (x - b)))
    return s


def density(I, zeta, dz, nodes):
    return [np.array([2 / np.pi * np.cosh(b_pv(x, I, zeta, dz) / 2) for x in t]) for t, _ in nodes]


def run(name, I, zeta, dz, npts=6):
    N = arcs_nodes(I, 300)
    g = density(I, zeta, dz, N)
    mass = sum(np.sum(w * gi * dz(t)) for (t, w), gi in zip(N, g))
    length = sum(np.sum(w * dz(t)) for t, w in N)
    e1 = 0.0
    for _ in range(npts):
        t0 = rng.uniform(I[0][0] - .5, I[-1][1] + .5)
        z = zeta(t0) + 1j * rng.choice([-1, 1]) * rng.uniform(.15, 1) * (1 if np.isreal(dz(np.array([t0]))).all() else 1)
        lhs = sum(np.sum(w * gi * dz(t) / (z - zeta(t))) for (t, w), gi in zip(N, g))
        e1 = max(e1, abs(lhs - 2 * np.sinh(b_off(z, I, zeta, dz) / 2)))
    e2 = 0.0
    for _ in range(npts):
        a, b = I[rng.integers(len(I))]
        x = a + (b - a) * rng.uniform(.15, .85)
        gx = 2 / np.pi * np.cosh(b_pv(x, I, zeta, dz) / 2)
        pv = gx * b_pv(x, I, zeta, dz)                    # int g(x) dw/(zeta(x)-w)
        for (t, w), gi in zip(N, g):
            pv += np.sum(w * (gi - gx) * dz(t) / (zeta(x) - zeta(t)))
        e2 = max(e2, abs(pv) / abs(gx))
    print(f'{name}: |Cnu_E - 2 sinh(b/2)| <= {e1:.1e};  |p.v.|/|g| on E <= {e2:.1e};  nu_E(C) - int_E dw = {abs(mass - length):.1e};'
          f'  min |g| = {min(np.min(np.abs(gi)) for gi in g):.3f}, g real and positive: {all(np.allclose(np.imag(gi), 0) and np.all(np.real(gi) > 0) for gi in g)}', flush=True)


line = (lambda t: t + 0j, lambda t: np.ones_like(t) + 0j)
run('line, 1 interval ', [(-1, 1)], *line)
run('line, 4 intervals', [(0, .1), (.13, .4), (.7, .72), (.9, 1.5)], *line)
wav = (lambda t: t + .08j * np.sin(3 * t), lambda t: 1 + .24j * np.cos(3 * t))
run('graph, slope 0.24', [(0, .3), (.5, .55), (.8, 1.4)], *wav)
ste = (lambda t: t + .5j * np.sin(3 * t), lambda t: 1 + 1.5j * np.cos(3 * t))
run('graph, slope 1.5 ', [(0, .3), (.5, .55), (.8, 1.4)], *ste)
cir = (lambda t: np.exp(1j * t), lambda t: 1j * np.exp(1j * t))


def circle():
    I = [(0, 1), (2, 2.5), (3, 4.5)]
    N = arcs_nodes(I, 300); g = density(I, *cir, N)
    e = 0
    for r in (.5, .8, 1.3, 2):
        for a in (.3, 1.7, 3.1, 5):
            z = r * np.exp(1j * a)
            e = max(e, abs(sum(np.sum(w * gi * cir[1](t) / (z - cir[0](t))) for (t, w), gi in zip(N, g)) - 2 * np.sinh(b_off(z, I, *cir) / 2)))
    print(f'circle, 3 arcs    : |Cnu_E - 2 sinh(b/2)| <= {e:.1e} (inside and outside)')
    for z, nm in ((.3 + .2j, 'inside'), (1.5, 'outside')):
        th = 2 * np.pi * (np.arange(4000) + .5) / 4000
        b = np.mean(1j * np.exp(1j * th) / (z - np.exp(1j * th))) * 2 * np.pi
        print(f'full circle, {nm}: b = {b:.4f}, 2 sinh(b/2) = {abs(2 * np.sinh(b / 2)):.1e}: the formula gives the zero measure')


circle()

# two crossing segments [-1,1] and i[-1,1]: outside the statement of Theorem 5, finite jumps only
def cross():
    x, w = np.polynomial.legendre.leggauss(300)
    th = np.pi / 2 * x
    # nodes graded at the end points and at the crossing point 0
    t = np.concatenate([-.5 + .5 * np.sin(th), .5 + .5 * np.sin(th)]); W = np.concatenate([np.pi / 4 * w * np.cos(th)] * 2)
    b1 = lambda z: np.log((z + 1) / (z - 1))            # int_{-1}^1 dt/(z-t), cut [-1,1]
    b2 = lambda z: b1(z / 1j)                           # int over i[-1,1]
    bR = np.log(np.abs((t + 1) / (t - 1))) + b2(t + 0j); bI = np.log(np.abs((t + 1) / (t - 1))) + b1(1j * t)
    gR, gI = 2 / np.pi * np.cosh(bR / 2), 2 / np.pi * np.cosh(bI / 2) * 1j
    e = 0
    for z in (.4 + .5j, -.7 + .2j, 1.4 - .3j, -.3 - .6j):
        e = max(e, abs(np.sum(W * gR / (z - t)) + np.sum(W * gI / (z - 1j * t)) - 2 * np.sinh((b1(z) + b2(z)) / 2)))
    print(f'two crossing segments: |Cnu_E - 2 sinh(b/2)| <= {e:.1e} (not claimed in the text)')


cross()

print('fat Cantor sets (level n, removed middle parts of relative length 4^-k): |E|, int_E cosh(h/2)^p')
I = [(0.0, 1.0)]
for lev in range(1, 9):
    J = []
    for a, b in I:
        c, d = (a + b) / 2, (b - a) * 4.0 ** (-lev) / 2
        J += [(a, c - d), (c + d, b)]
    I = J
    A, B = np.array([a for a, _ in I]), np.array([b for _, b in I])
    x0, w0 = np.polynomial.legendre.leggauss(24)
    tot = {p: 0.0 for p in (1, 1.5, 1.9, 2)}
    for a, b in I:
        th = np.pi / 2 * x0; t = (a + b) / 2 + (b - a) / 2 * np.sin(th); w = np.pi / 2 * w0 * (b - a) / 2 * np.cos(th)
        # log-distance to the end points computed from the exact offsets
        la, lb = np.log((b - a) / 2 * (1 + np.sin(th))), np.log((b - a) / 2 * (1 - np.sin(th)))
        h = np.zeros(len(t))
        for u, v in zip(A, B):
            h += (la if u == a else np.log(np.abs(t - u))) - (lb if v == b else np.log(np.abs(t - v)))
        for p in tot:
            tot[p] += np.sum(w * np.cosh(h / 2) ** p)
    if lev in (2, 4, 6, 8):
        print(f'  n={lev}: |E| = {np.sum(B - A):.6f}, (2/pi)*int cosh = {2 / np.pi * tot[1]:.6f}, p=1.5: {tot[1.5]:.4f}, p=1.9: {tot[1.9]:.3f}, p=2 (24 nodes, divergent): {tot[2]:.1f}', flush=True)

# Theorem 4: nu = dx on [-1,1] is not a solution; one-sided limits of (C nu)^2 at x are (C(nu)(x) -+ i pi)^2
x = .3
for r in (1e-2, 1e-4, 1e-6):
    up, dn = (np.log((x + s * 1j * r + 1) / (x + s * 1j * r - 1)) ** 2 for s in (1, -1))
    print(f'nu = dx on [-1,1], x=0.3, r={r:g}: (Cnu)^2 above {up:.4f}, below {dn:.4f}; C(nu)(x) = {np.log(1.3 / .7):.4f}')
