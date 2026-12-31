# Curated by Paata Ivanisvili
"""(7.7), second run: gamma is integrated together with (omega, sigma) (no interpolation);
generic start points (not only separatrices), several complex parameters."""
import numpy as np
from scipy.integrate import solve_ivp
from common import *


def field(fs, th, z, zs):
    a = fs[0](z, 1) + th[0] * fs[1](z, 1) + th[1] * fs[2](z, 1)
    b = fs[0](z) + th[0] * fs[1](z) + th[1] * fs[2](z)
    w = np.conj(zs)
    tc = np.conj(th)
    a2 = fs[0](w, 1) + tc[0] * fs[1](w, 1) + tc[1] * fs[2](w, 1)
    b2 = fs[0](w) + tc[0] * fs[1](w) + tc[1] * fs[2](w)
    return z - np.conj(a2 / b2), zs - a / b


worst = 0
cnt = 0
for seed in range(20, 60):
    rng = np.random.default_rng(seed)
    f, g1, g2 = gef(rng, 30), gef(rng, 30), gef(rng, 30)
    z0 = complex(*rng.uniform(-1, 1, 2))
    if abs(f(z0)) * np.exp(-abs(z0) ** 2 / 2) < 0.4 or abs(X(f, z0)) < 0.05:
        continue
    th = (rng.standard_normal(2) + 1j * rng.standard_normal(2)) * 0.01
    om0 = complex(*rng.uniform(-0.05, 0.05, 2))
    T = 0.25

    def rhs(r, y):
        z, om = y[0], y[1]
        x = X(f, z)
        c = F(f, z) * x * x / abs(x) ** 2
        v1, v2 = field((f, g1, g2), th, z + 1j * om * x, np.conj(z) - 1j * om * np.conj(x))
        e1 = (v1 - x - 1j * om * x * (1 + np.conj(c))) / x
        e2 = (v2 - np.conj(x) + 1j * om * np.conj(x) * (1 + c)) / np.conj(x)
        ep, em = e1 + e2, e1 - e2
        s1 = (1 - om * c.imag) / (1 + om * c.imag + ep / 2)
        return [x, -om * (1 - c.real) + s1 * (om * (1 + c.real) + em / 2j), s1 - 1]

    so = solve_ivp(rhs, (0, T), [z0, om0, 0j], method="DOP853", rtol=1e-11, atol=1e-13)
    if not so.success or abs(f(so.y[0, -1])) * np.exp(-abs(so.y[0, -1]) ** 2 / 2) < 0.1:
        continue
    z, om, sg = so.y[:, -1]
    x0, x = X(f, z0), X(f, z)
    tau = T + sg
    q = solve_ivp(lambda t, y: [tau * v for v in field((f, g1, g2), th, y[0], y[1])], (0, 1),
                  [z0 + 1j * om0 * x0, np.conj(z0) - 1j * om0 * np.conj(x0)], method="DOP853", rtol=1e-11, atol=1e-13)
    err = abs(q.y[0, -1] - z - 1j * om * x) + abs(q.y[1, -1] - np.conj(z) + 1j * om * np.conj(x))
    worst = max(worst, err)
    cnt += 1
print("cases", cnt, " worst error of (7.6)/(7.7):", worst)
