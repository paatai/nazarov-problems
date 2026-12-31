# Curated by Paata Ivanisvili
"""(7.3) and (7.7): exact formulas, also for complex parameters theta in C^2.
Independent check: integrate (7.7) for (omega, sigma); then integrate the complexified flow
dZ/dtau = X_theta(Z) along the straight complex path 0 -> r+sigma(r) and compare with (7.6)."""
import numpy as np
from scipy.integrate import solve_ivp
from common import *

rng = np.random.default_rng(3)


def field(fs, th, z, zs):
    """complexified field; fs=(f,g1,g2)"""
    a = fs[0](z, 1) + th[0] * fs[1](z, 1) + th[1] * fs[2](z, 1)
    b = fs[0](z) + th[0] * fs[1](z) + th[1] * fs[2](z)
    w = np.conj(zs)
    tc = np.conj(th)
    a2 = fs[0](w, 1) + tc[0] * fs[1](w, 1) + tc[1] * fs[2](w, 1)
    b2 = fs[0](w) + tc[0] * fs[1](w) + tc[1] * fs[2](w)
    return z - np.conj(a2 / b2), zs - a / b


def run(seed):
    rng = np.random.default_rng(seed)
    f, g1, g2 = gef(rng), gef(rng), gef(rng)
    ss = saddles(f, 1.5, 14)
    if not ss:
        return None
    s = ss[0]
    e = unstable_dir(f, s)
    eps = 1e-6
    z0 = s + eps * e
    r_end = 0.9
    # start point: go to distance .05
    sol = flow(f, z0, 0, 12, events=None)
    ts = np.linspace(0, sol.t[-1], 4000)
    zz = sol.sol(ts)
    zz = zz[0] + 1j * zz[1]
    i0 = np.argmax(abs(zz - s) > 0.05)
    t0 = ts[i0]
    # keep off zeros
    ff = np.array([abs(f(z)) * np.exp(-abs(z) ** 2 / 2) for z in zz])
    i1 = i0
    while i1 < len(ts) - 1 and ff[i1] > 0.05 and ts[i1] - t0 < r_end:
        i1 += 1
    T = ts[i1] - t0
    gam = lambda r: complex(*sol.sol(t0 + r))

    # (7.3)
    err73 = 0
    for r in np.linspace(0.1 * T, 0.9 * T, 7):
        d = 1e-5

        def cc(r):
            z = gam(r)
            x = X(f, z)
            return F(f, z) * x * x / abs(x) ** 2, x

        c, x = cc(r)
        cp, xp = cc(r + d)
        cm, xm = cc(r - d)
        dc = (cp - cm) / (2 * d)
        rhs = 2j * c * c.imag + F1(f, gam(r)) * x * x * x / abs(x) ** 2
        dl = (np.log(xp / x) - np.log(xm / x)) / (2 * d)
        err73 = max(err73, abs(dc - rhs) / (1 + abs(rhs)), abs(dl - (1 - np.conj(c))) / (1 + abs(c)))

    th = np.array([0.012 + 0.02j, -0.015 + 0.01j])
    om0 = 0.02 - 0.03j

    def rhs(r, y):
        om = y[0]
        z = gam(r)
        x = X(f, z)
        c = F(f, z) * x * x / abs(x) ** 2
        Z = z + 1j * om * x
        Zs = np.conj(z) - 1j * om * np.conj(x)
        v1, v2 = field((f, g1, g2), th, Z, Zs)
        e1 = (v1 - x - 1j * om * x * (1 + np.conj(c))) / x
        e2 = (v2 - np.conj(x) + 1j * om * np.conj(x) * (1 + c)) / np.conj(x)
        ep, em = e1 + e2, e1 - e2
        s1 = (1 - om * c.imag) / (1 + om * c.imag + ep / 2)
        return [-om * (1 - c.real) + s1 * (om * (1 + c.real) + em / 2j), s1 - 1]

    so = solve_ivp(rhs, (0, T), [om0, 0j], method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True)
    if not so.success:
        return None
    errs = []
    z, x = gam(0), X(f, gam(0))
    Z0 = [z + 1j * om0 * x, np.conj(z) - 1j * om0 * np.conj(x)]
    for r in np.linspace(0.3, 1, 4) * T:
        om, sg = so.sol(r)
        tau = r + sg

        def rh(t, y):
            v = field((f, g1, g2), th, y[0], y[1])
            return [tau * v[0], tau * v[1]]

        q = solve_ivp(rh, (0, 1), Z0, method="DOP853", rtol=1e-11, atol=1e-13)
        z, x = gam(r), X(f, gam(r))
        t = [z + 1j * om * x, np.conj(z) - 1j * om * np.conj(x)]
        errs.append(abs(q.y[0, -1] - t[0]) + abs(q.y[1, -1] - t[1]))
    return T, err73, max(errs), abs(om), abs(sg)


for seed in range(1, 11):
    out = run(seed)
    if out is None:
        print(seed, "skipped")
        continue
    print("seed %2d  T=%.3f  err(7.3)=%.1e  err(7.6-7.7)=%.1e   |omega(T)|=%.3f |sigma(T)|=%.3f" % ((seed,) + out))
