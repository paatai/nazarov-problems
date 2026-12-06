"""Independent check of a double edge in a GEF sample (no patches): direct series summation of
f = sum xi_n z^n / sqrt(n!), critical points refined in 30-digit arithmetic, separatrices re-traced with an
adaptive Runge-Kutta solver on h = f'/f evaluated from the series in double precision.
Usage: python3 verify_double.py [SEED s1x s1y s2x s2y mx my m1x m1y m2x m2y ax ay bx by]   (default: sample 201963)
(s1, s2: the two saddles; m: lens maximum; m1, m2: the other maxima of s1, s2; a, b: the two zeros)"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import math
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp
from scipy.special import gammaln

SEED, K = (int(sys.argv[1]) if len(sys.argv) > 1 else 201963), 1100
rng = np.random.default_rng(SEED)
x = rng.standard_normal(2 * K)
xi = (x[0::2] + 1j * x[1::2]) / math.sqrt(2.0)
n = np.arange(K)
lnf = 0.5 * gammaln(n + 1)


def series(z, w=None):
    """f, f', f'' at z, scaled by a common positive factor (irrelevant for h = f'/f)."""
    r = abs(z)
    lr = math.log(r)
    lt = n * lr - lnf
    sh = lt.max()
    t = xi * np.exp(lt - sh + 1j * n * math.atan2(z.imag, z.real))
    f = t.sum()
    fp = (t[1:] * n[1:]).sum() / z
    fpp = (t[2:] * n[2:] * (n[2:] - 1)).sum() / z ** 2
    return f, fp, fpp


def h_hp(z):
    f, fp, fpp = series(z)
    h = fp / f
    return h, fpp / f - h * h


mp.mp.dps = 30
xim = [mp.mpc(float(c.real), float(c.imag)) for c in xi]
sq = [mp.sqrt(mp.factorial(k)) for k in range(K)]


def mp_f(z):
    s0 = s1 = s2 = mp.mpc(0)
    zp = mp.mpc(1)
    for k in range(K):
        c = xim[k] / sq[k]
        s0 += c * zp
        if k + 1 < K:
            s1 += (k + 1) * xim[k + 1] / sq[k + 1] * zp
        if k + 2 < K:
            s2 += (k + 2) * (k + 1) * xim[k + 2] / sq[k + 2] * zp
        zp *= z
    return s0, s1, s2


def refine(z0, it=8):
    z = mp.mpc(z0.real, z0.imag)
    for _ in range(it):
        f, fp, fpp = mp_f(z)
        h = fp / f
        hp = fpp / f - h * h
        F = h - mp.conj(z)
        dz = (-mp.conj(hp) * F - mp.conj(F)) / (abs(hp) ** 2 - 1)
        z += dz
    f, fp, fpp = mp_f(z)
    h = fp / f
    hp = fpp / f - h * h
    return complex(z), float(1 - abs(hp) ** 2), float(abs(h - mp.conj(z)))


def refine_zero(z0, it=8):
    z = mp.mpc(z0.real, z0.imag)
    for _ in range(it):
        f, fp, _ = mp_f(z)
        z -= f / fp
    return complex(z)


def trace(z0, sign, targets, rc, smax=30.0):
    def rhs(t, y):
        h, _ = h_hp(complex(y[0], y[1]))
        g = (np.conj(h) - complex(y[0], y[1])) * sign
        a = abs(g)
        return [g.real / a, g.imag / a]

    evs = []
    for p, r in zip(targets, rc):
        def ev(t, y, p=p, r=r):
            return abs(complex(y[0], y[1]) - p) - r
        ev.terminal = True
        evs.append(ev)
    sol = solve_ivp(rhs, (0, smax), [z0.real, z0.imag], method="DOP853", events=evs, rtol=1e-11, atol=1e-12,
                    max_step=0.005)
    for k in range(len(targets)):
        if len(sol.t_events[k]):
            return k, float(sol.t_events[k][0])
    return -1, float(sol.t[-1])


if __name__ == "__main__":
    if len(sys.argv) > 2:
        v = [float(t) for t in sys.argv[2:16]]
        pts = [complex(v[2 * i], v[2 * i + 1]) for i in range(7)]
        s_in, m_in, z_in = pts[0:2], pts[2:5], pts[5:7]
    else:
        s_in = [complex(-4.760226417864, -14.756922830), complex(-4.700756974638, -14.904910842)]
        m_in = [complex(-4.72337606704655, -14.840218430032634), complex(-5.858178233857272, -13.702048227171774),
                complex(-5.679035344608999, -16.87711243939018)]
        z_in = [complex(-5.641852856919965, -15.525672158799274), complex(-3.5222847387787524, -14.039181314128527)]
    out = dict(seed=SEED, K=K, saddles=[], maxima=[], zeros=[])
    S = [refine(s) for s in s_in]
    Mx = [refine(m) for m in m_in]
    Z = [refine_zero(z) for z in z_in]
    for (z, D, res), z0 in zip(S, s_in):
        out["saddles"].append(dict(s=[z.real, z.imag], D=D, residual=res, shift_from_patch_value=abs(z - z0)))
    for (z, D, res), z0 in zip(Mx, m_in):
        out["maxima"].append(dict(m=[z.real, z.imag], D=D, residual=res, shift_from_patch_value=abs(z - z0)))
    for z, z0 in zip(Z, z_in):
        out["zeros"].append(dict(a=[z.real, z.imag], shift_from_patch_value=abs(z - z0)))
    zs = [z for z in Z]
    ms = [m[0] for m in Mx]
    ends = []
    for (s, D, _) in S:
        _, hp = h_hp(s)
        A = np.exp(-0.5j * np.angle(hp))
        e = []
        for v, sg, tg, rc in ((1j * A, -1, zs, [0.02, 0.02]), (-1j * A, -1, zs, [0.02, 0.02]),
                              (A, 1, ms, [0.004, 0.004, 0.004]), (-A, 1, ms, [0.004, 0.004, 0.004])):
            k, L = trace(s + 1e-7 * v, sg, tg, rc)
            e.append([k, L])
        ends.append(e)
    out["separatrix_ends"] = ends
    out["note"] = ("ends: [target index, arc length]; descending targets = zeros a,b (indices 0,1); ascending targets "
                   "= maxima [m (lens), m1, m2] (indices 0,1,2); -1 = not reached within the arc length limit")
    print(json.dumps(out, indent=1))
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(here, "results"), exist_ok=True)
    with open(os.path.join(here, "results", f"double_{SEED}_independent.json"), "w") as fh:
        json.dump(out, fh, indent=1)
