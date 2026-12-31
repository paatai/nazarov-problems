# Curated by Paata Ivanisvili
"""Lemma 19: phi''(h)+phi''(ih) = q(h) if V_h(r_2)=0, with
phi(theta) = e^{-2 rho(r_a)} (omega_theta(r_a) - omega^W_theta(r_a)), W_theta through gamma(r_2).
Also: phi'(0) = Im V_g(r_2) for a general g (Lemma 18(a)), and the size of the defect if V(r_2) != 0.
f_theta = f(1+theta h): direction g = h f."""
import numpy as np
from scipy.integrate import solve_ivp, quad
from common import *

RT, AT = 1e-12, 1e-15


def setup(seed):
    rng = np.random.default_rng(seed)
    f = gef(rng, 40)
    ss = saddles(f, 1.6, 12)
    for s in ss:
        for sg in (1, -1):
            e = unstable_dir(f, s) * sg
            sol = flow(f, s + 1e-6 * e, 0, 14, rtol=RT, atol=AT)
            ts = np.linspace(0, sol.t[-1], 6000)
            zz = sol.sol(ts)
            zz = zz[0] + 1j * zz[1]
            i0 = np.argmax(abs(zz - s) > 0.05)
            t0 = ts[i0]
            ff = np.array([abs(f(z)) * np.exp(-abs(z) ** 2 / 2) for z in zz])
            i1 = i0
            while i1 < len(ts) - 1 and ff[i1] > 0.12:
                i1 += 1
            T = ts[i1] - t0
            if T > 0.7:
                yield f, s, e, t0, T, sol


def Xh(f, h, dh, th, z):
    # f_theta'/f_theta = f'/f + th h'/(1+th h)
    return z - np.conj(f(z, 1) / f(z) + th * dh(z) / (1 + th * h(z)))


def cross(f, h, dh, th, z0, t_guess, p, x, back):
    """integrate from z0 for about t_guess, then Newton to the normal line {<z-p,x>=0}; return omega"""
    y = [z0.real, z0.imag]

    def rhs(t, y):
        v = Xh(f, h, dh, th, complex(y[0], y[1]))
        return [v.real, v.imag]

    t = 0.0
    z = z0
    dt = t_guess
    for it in range(30):
        q = solve_ivp(rhs, (0, dt), [z.real, z.imag], method="DOP853", rtol=RT, atol=AT)
        z = complex(q.y[0, -1], q.y[1, -1])
        v = Xh(f, h, dh, th, z)
        g = ((z - p) * np.conj(x)).real
        dt = -g / (v * np.conj(x)).real
        if abs(dt) < 1e-14:
            break
    return ((z - p) * np.conj(1j * x)).real / abs(x) ** 2


def test(f, s, e, t0, T, sol, ra, r2, kind):
    gam = lambda r: complex(*sol.sol(t0 + r))
    u = lambda z: z - s
    if kind == 0:
        H0 = (lambda z: u(z) ** 2, lambda z: 2 * u(z))
        H1 = (lambda z: u(z) ** 3, lambda z: 3 * u(z) ** 2)
    else:
        zt = 3 * np.exp(1j * kind)
        H0 = (lambda z: u(z) ** 2 * np.exp(zt * u(z)), lambda z: (2 * u(z) + zt * u(z) ** 2) * np.exp(zt * u(z)))
        H1 = (lambda z: u(z) ** 3, lambda z: 3 * u(z) ** 2)

    # V along gamma from -infinity (start point at time -t0): integrate with gamma
    def rhs(t, y):
        z = y[0]
        x = X(f, z)
        w = np.exp(-2 * (t - t0))
        return [x, w * H0[1](z) * x, w * H1[1](z) * x]

    q = solve_ivp(rhs, (0, t0 + r2), [s + 1e-6 * e, 0j, 0j], method="DOP853", rtol=RT, atol=1e-16)
    a0, a1 = q.y[1, -1], q.y[2, -1]
    res = {}
    for mode in ("V=0", "general"):
        c1 = -a0 / a1 if mode == "V=0" else 0.6 - 0.4j
        h = lambda z: H0[0](z) + c1 * H1[0](z)
        dh = lambda z: H0[1](z) + c1 * H1[1](z)
        Vend = a0 + c1 * a1

        # quadratic form q(h) = -4 int e^{2r}|X|^{-2}[Im(conj V Vdot)+|V|^2 alpha']
        def rh(t, y):
            z = y[0]
            x = X(f, z)
            V = y[1]
            c = F(f, z) * x * x / abs(x) ** 2
            Vd = np.exp(-2 * (t - t0)) * dh(z) * x
            I = np.exp(2 * (t - t0)) / abs(x) ** 2 * ((np.conj(V) * Vd).imag + abs(V) ** 2 * c.imag)
            return [x, Vd, -4 * I]

        Q = solve_ivp(rh, (0, t0 + r2), [s + 1e-6 * e, 0j, 0j], method="DOP853", rtol=RT, atol=1e-16)
        qq = Q.y[2, -1].real
        p, x = gam(ra), X(f, gam(ra))
        pref = np.exp(-2 * ra) * abs(x) ** 2
        p2 = gam(r2)

        def phi(th):
            # unstable direction of f_theta at s: F_theta(s) = F(s)+theta h''(s) (h(s)=h'(s)=0)
            d = 1e-4
            hh = (dh(s + d) - dh(s - d)) / (2 * d)
            FF = F(f, s) + th * hh
            ee = np.sqrt(-np.conj(FF) / abs(FF) + 0j)
            if (ee * np.conj(e)).real < 0:
                ee = -ee
            o1 = cross(f, h, dh, th, s + 1e-6 * ee, t0 + ra, p, x, False)
            o2 = cross(f, h, dh, th, p2, -(r2 - ra), p, x, True)
            return pref * (o1 - o2)

        out = []
        for rot in (1, 1j):
            hs, dhs = h, dh
            h_, dh_ = h, dh
            hr = (lambda r: (lambda z: r * h_(z)))(rot)
            dhr = (lambda r: (lambda z: r * dh_(z)))(rot)

            def phir(th):
                d = 1e-4
                hh = (dhr(s + d) - dhr(s - d)) / (2 * d)
                FF = F(f, s) + th * hh
                ee = np.sqrt(-np.conj(FF) / abs(FF) + 0j)
                if (ee * np.conj(e)).real < 0:
                    ee = -ee
                o1 = cross(f, hr, dhr, th, s + 1e-6 * ee, t0 + ra, p, x, False)
                o2 = cross(f, hr, dhr, th, p2, -(r2 - ra), p, x, True)
                return pref * (o1 - o2)

            # 4th order differences
            H = 1.5e-3
            v = [phir(k * H) for k in (-2, -1, 1, 2)]
            v0 = phir(0.0)
            d1 = (v[0] - 8 * v[1] + 8 * v[2] - v[3]) / (12 * H)
            d2 = (-v[0] + 16 * v[1] - 30 * v0 + 16 * v[2] - v[3]) / (12 * H * H)
            out.append((v0, d1, d2))
        res[mode] = (Vend, out, qq)
    return res


n = 0
for seed in range(1, 40):
    for tup in setup(seed):
        f, s, e, t0, T, sol = tup
        for kind in (0, 1.0):
            r = test(f, s, e, t0, T, sol, 0.45 * T, 0.85 * T, kind)
            for mode in r:
                Vend, out, qq = r[mode]
                s2 = out[0][2] + out[1][2]
                print("seed %d kind %.0f T=%.2f %-8s phi(0)=%.0e  phi'(h)=%.6f ImV(r2)=%.6f | phi'(ih)=%.6f ReV=%.6f | phi''sum=%.6f  q(h)=%.6f"
                      % (seed, kind, T, mode, abs(out[0][0]), out[0][1], Vend.imag, out[1][1], Vend.real, s2, qq))
        n += 1
        break
    if n >= 5:
        break
