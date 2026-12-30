# Curated by Paata Ivanisvili
# Tests of Step 2 of Part A (stability of lines), d = 3 and general cross-sections.
# (a) e_1.g_M(t e_1) -> int_0^oo (phi(t-u)-phi(t+u)) du/u > 0 as M -> oo;
# (b) int (H phi)^2 phi dt = (pi^2/3) int phi^3 dt (this is the loss in the limit);
# (c) product tubes phi(z)dz x tau: the transversal field is pi*phi(z)*F_tau(x'), and
#     int |F_tau|^2 dtau = (1/3) E[cos A+cos B+cos C] >= 1/3, so Step 2 is sharp for flat cross-sections;
# (d) a true tube in R^3 (uniform disc, radius delta): both sides of (2) by direct quadrature.
import numpy as np
from numpy.polynomial.legendre import leggauss

g8, w8 = leggauss(16)


def phi(t):
    t = np.asarray(t, float)
    out = np.zeros_like(t)
    ok = np.abs(t) < 1
    out[ok] = np.exp(1 - 1 / (1 - t[ok] ** 2))
    return out


def chi1(t):
    """smooth, 1 on [0,1], 0 beyond 2"""
    t = np.abs(np.asarray(t, float))
    s = np.clip(2 - t, 0, 1)
    f = lambda v: np.where(v > 0, np.exp(-1 / np.maximum(v, 1e-12)), 0)
    return f(s) / (f(s) + f(1 - s))


def panels(edges):
    a, b = edges[:-1], edges[1:]
    x = (a + b)[:, None] / 2 + (b - a)[:, None] / 2 * g8
    w = (b - a)[:, None] / 2 * w8
    return x.ravel(), w.ravel()


def I_inf(t):
    x, w = panels(np.concatenate([[0], np.geomspace(1e-6, 2 + t, 60)]))
    return np.sum(w * (phi(t - x) - phi(t + x)) / x)


def g_M(t, M):
    x, w = panels(np.concatenate([[0], np.geomspace(1e-6, 2 * M + 2, 120)]))
    f = lambda s: (phi(s) - phi(t)) * chi1(s / M)
    # K(y-w) = 1/(t-s)
    return np.sum(w * f(t - x) / x) - np.sum(w * f(t + x) / x)


print("(a) t, limit, g_M for M = 2, 8, 32, 128, M*(difference)")
for t in (0.1, 0.4, 0.7, 0.95):
    L = I_inf(t)
    v = [g_M(t, M) for M in (2, 8, 32, 128)]
    print("   ", t, f"{L:.6f}", " ".join(f"{q:.6f}" for q in v), f"{128*(v[-1]-L):.4f}")

x, w = panels(np.linspace(-1, 1, 41))
H = np.array([np.sign(t) * I_inf(abs(t)) if t != 0 else 0 for t in x])
print("(b) int (H phi)^2 phi =", np.sum(w * H ** 2 * phi(x)), "  (pi^2/3) int phi^3 =", np.pi ** 2 / 3 * np.sum(w * phi(x) ** 3))

rng = np.random.default_rng(5)


def cosines(P):
    x, y, z = P
    u = lambda a: a / np.linalg.norm(a, axis=1, keepdims=True)
    return (np.sum(u(x - y) * u(x - z), 1) + np.sum(u(y - x) * u(y - z), 1) + np.sum(u(z - x) * u(z - y), 1))


n = 1000000
print("(c) int |F_tau|^2 dtau = (1/3)E[cos A+cos B+cos C]:")
disc = [np.sqrt(rng.random(n))[:, None] * (lambda a: np.stack([np.cos(a), np.sin(a)], 1))(2 * np.pi * rng.random(n)) for _ in range(3)]
circ = [(lambda a: np.stack([np.cos(a), np.sin(a)], 1))(2 * np.pi * rng.random(n)) for _ in range(3)]
seg = [np.stack([rng.random(n), 1e-9 * rng.random(n)], 1) for _ in range(3)]
ell = [p * np.array([1, 0.05]) for p in disc]
for name, P in (("disc", disc), ("circle", circ), ("segment", seg), ("thin ellipse", ell)):
    print("   ", name, cosines(P).mean() / 3)


def ring(rho, zeta, a):
    """R^1 field at (rho, zeta) of the unit mass on the ring of radius a at height 0"""
    q = 1 / np.sqrt(((rho - a) ** 2 + zeta ** 2) * ((rho + a) ** 2 + zeta ** 2))
    return (1 + (rho ** 2 - a ** 2 - zeta ** 2) * q) / (2 * rho), zeta * q


print("(d) tube of radius delta, density phi(z)dz x uniform disc: L^2(sigma)-norms squared of R_z and of the radial part")
for delta in (0.3, 0.1, 0.03, 0.01):
    zz, wz = panels(np.linspace(0, 1, 7))
    wz = 2 * wz                                # symmetric in z
    r, wr = panels(np.array([0, 0.25, 0.5, 0.75, 1.0]))
    mr = 2 * r * wr                            # uniform probability on the disc
    ra, wa = panels(np.array([0, 0.2, 0.4, 0.6, 0.8, 1.0]) + 0.0)
    ma = 2 * ra * wa
    sR = sZ = 0.0
    for z0, w0 in zip(zz, wz):
        ed = np.concatenate([[0], delta * np.geomspace(1e-3, 1, 10)[:-1], np.geomspace(delta, 1 + z0, 14)])
        u, wu = panels(ed)
        for r0, m0 in zip(r, mr):
            RR, ZZ = 0.0, 0.0
            for sgn in (1, -1):
                zp = z0 - sgn * u               # source height, zeta = z0 - zp = sgn*u
                fr, fz = ring(delta * r0, sgn * u[:, None], delta * ra[None, :])
                q = (phi(zp) * wu)[:, None] * ma[None, :]
                RR += np.sum(fr * q)
                ZZ += np.sum(fz * q)
            sR += w0 * m0 * phi(np.array([z0]))[0] * RR ** 2
            sZ += w0 * m0 * phi(np.array([z0]))[0] * ZZ ** 2
    print(f"    delta={delta}: |R_z|^2 = {sZ:.5f}   |R_rad|^2 = {sR:.5f}   ratio = {sZ/sR:.4f} (must be <= 1)")
