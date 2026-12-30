# Curated by Paata Ivanisvili
# Test of (3.3), (3.4) in N054: Z(s_0+a-lam b, v_0+b) = z_0+(a+ib)/F(z_0)+o(r), lam = -Im g(x)/Re g(x) (density g of e^{i th} nu),
# v_0+b = the point at flux distance b to the LEFT of the line.  Here g = e^{i th}|g|, so lam = -tan th on both sides of E.
import numpy as np
from lines_test import Sol

def line(S, th, x0, up0, smax, h0=2e-3):
    """positions Z(s) on a fine s-grid (RK4 in s with dz/ds = 1/(e^{i th}F), step limited by arc length)"""
    e = np.exp(1j * th); z = np.array([x0 + (1e-13j if up0 else -1e-13j)]); up = np.array([up0]); s = 0.0
    out = [(0.0, z[0])]
    f = lambda q: 1 / (e * S.F(q, up))
    while s < smax:
        d = np.min(np.abs(z - S.pts)); h = min(h0, 0.05 * d + 1e-9) * abs(e * S.F(z, up)[0]); h = min(h, smax - s + 1e-15)
        k1 = f(z); k2 = f(z + h * k1 / 2); k3 = f(z + h * k2 / 2); k4 = f(z + h * k3)
        zn = z + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        if (up[0] and zn.imag[0] < 0) or (not up[0] and zn.imag[0] > 0):
            up = ~up
        z = zn; s += h; out.append((s, z[0]))
    return z[0], up[0]

S = Sol(2)
for th in (0.35, 1.1):
    for up0 in (True, False):
        for x in (S.E1[1].mean() + 0.01, S.E1[3].mean() - 0.02):
            g = abs(S.F(np.array([x + 0j]), np.array([True]))[0]) / np.pi
            b = 1e-4
            dx = b / (np.pi * g * np.cos(th))
            x2 = x - dx if up0 else x + dx        # left of a line that leaves upwards (downwards)
            for s0 in (0.5, 1.5):
                z1, u1 = line(S, th, x, up0, s0); z2, u2 = line(S, th, x2, up0, s0)
                F0 = np.exp(1j * th) * S.F(np.array([z1]), np.array([u1]))[0]
                q = (z2 - z1) * F0 / b            # should be lam + i
                print('th=%.2f side=%s s0=%.1f  (Z(s0,v0+b)-Z(s0,v0))F/b = %8.4f %+8.4f i   expected %8.4f + 1 i' % (th, 'above' if up0 else 'below', s0, q.real, q.imag, -np.tan(th)))
