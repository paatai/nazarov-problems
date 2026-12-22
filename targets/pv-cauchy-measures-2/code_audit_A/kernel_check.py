# Curated by Paata Ivanisvili
"""Hostile audit A, N054, second target: Section 3 of constructor_A.md (evidence only).

Phi is of the form used in the proof, (6.2): max(delta*dist(x,F), max_y(l(y)-delta|x-y|)), with random finite F and random l.
(1) constant Phi: S(x,y,z) >= 0;
(2) variable Phi: S >= -C_3*delta*Phi(x)^(-2), and S < 0 only if |x-y|, |x-z| <= 3*Phi(x), for each of the three vertices x;
    in fact S >= 0 for all delta <= 1/100 (see the report, Section 2); negative values appear only for much larger delta;
(3) k != 0 implies |x-y| >= 0.99*max(Phi(x),Phi(y)); constants in (3.3) and (3.4).
"""
import numpy as np

rng = np.random.default_rng(20261222)


def step(t):
    """smooth, nondecreasing, 0 for t<=1, 1 for t>=2"""
    u = np.clip(t - 1.0, 0.0, 1.0)
    a = np.where(u > 0, np.exp(-1.0 / np.maximum(u, 1e-300)), 0.0)
    b = np.where(u < 1, np.exp(-1.0 / np.maximum(1 - u, 1e-300)), 0.0)
    return a / (a + b)


def make_phi(delta, nF=40):
    F = rng.uniform(-1, 1, nF) + 1j * rng.uniform(-1, 1, nF)
    l = 10.0 ** rng.uniform(-3, -1, nF)
    return lambda x: np.maximum(delta * np.min(np.abs(x[:, None] - F), 1), np.max(l - delta * np.abs(x[:, None] - F), 1))


def kern(x, y, px, py):
    d = np.abs(x - y)
    c = step(d / (0.5 * (px + py)))
    out = np.zeros(len(x), complex)
    m = (c > 0) & (d > 0)
    out[m] = c[m] / (x[m] - y[m])
    return out


def S(x, y, z, px, py, pz):
    kxy, kxz, kyz = kern(x, y, px, py), kern(x, z, px, pz), kern(y, z, py, pz)
    return np.real(kxy * np.conj(kxz) + (-kxy) * np.conj(kyz) + (-kxz) * np.conj(-kyz))


def rpt(center, scale, n):
    return center + scale * 10.0 ** rng.uniform(-1.5, 1.2, n) * np.exp(2j * np.pi * rng.random(n))


n = 60000
for delta in (0.001, 0.01, 0.1, 0.3, 0.6, 0.9):
    neg, nneg, supp_ok, k32, k33, k34, cst = 0.0, 0, True, 9.0, 0.0, 0.0, 0.0
    for rep in range(12):
        phi = make_phi(delta)
        x = rng.uniform(-1.2, 1.2, n) + 1j * rng.uniform(-1.2, 1.2, n)
        px = phi(x)
        y, z = rpt(x, px, n), rpt(x, px, n)
        if rep % 3 == 1:            # nearly collinear, obtuse triangles
            z = x - (y - x) * rng.uniform(0.2, 5, n) * np.exp(1j * 10.0 ** rng.uniform(-6, 0, n))
        if rep % 3 == 2:            # y close to x
            y = x + (y - x) * 1e-2
        py, pz = phi(y), phi(z)
        s = S(x, y, z, px, py, pz)
        neg = min(neg, np.min(s * px ** 2) / delta)
        bad = s < -1e-9 / px ** 2 * delta
        nneg += int(bad.sum())
        if bad.any():
            dmax = np.maximum(np.maximum(abs(x - y), abs(x - z)), abs(y - z))
            for p in (px, py, pz):
                supp_ok &= bool(np.all(dmax[bad] <= 3 * p[bad]))
        c0 = np.full(n, 0.05)
        s0 = S(x, y, z, c0, c0, c0)
        scale = np.minimum(1 / 0.05 ** 2, 1 / (abs(x - y) * abs(x - z) + 1e-300))
        cst = min(cst, np.min(s0 / scale))
        k = kern(x, y, px, py)
        m = k != 0
        if m.any():
            k32 = min(k32, np.min(abs(x - y)[m] / np.maximum(px, py)[m]))
        x1 = x + abs(x - y) / 2 * rng.random(n) * np.exp(2j * np.pi * rng.random(n))
        k33 = max(k33, np.max(abs(k - kern(x1, y, phi(x1), py)) * abs(x - y) ** 2 / np.maximum(abs(x - x1), 1e-300)))
        x2 = x + px / 10 * rng.random(n) * np.exp(2j * np.pi * rng.random(n))
        k34 = max(k34, np.max(abs(k - kern(x2, y, phi(x2), py)) * (abs(x - y) + px + py) ** 2 / np.maximum(abs(x - x2), 1e-300)))
    tail = f'min S*Phi^2/delta = {neg:.4f}, all negative values at diameter <= 3 Phi: {supp_ok}' if nneg else 'no negative value'
    print(f'delta={delta}: constant Phi: min S/scale = {cst:.1e}; variable Phi: {nneg} negative values of S, {tail};'
          f' min |x-y|/max Phi with k!=0: {k32:.4f}; constants in (3.3): {k33:.1f}, (3.4): {k34:.1f}', flush=True)
print('triples tested for each delta:', 12 * n)
