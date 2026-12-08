"""Numerical checks for the paper (evidence only; no proof depends on them).

Single-threaded; needs numpy, scipy, mpmath.  Run:  python3 check_constants.py > check_constants.txt

1. Closed forms rho_m(s), (1 + rho_m(s)^2)^{1/2}, N_0, c_F = N_0/rho_m(s); decimals rounded DOWN;
   c_F also by direct quadrature of the in-plane field of |w|^{s-m}.
2. Kernel identities (I0)-(I2) for m = 2 by direct quadrature in polar coordinates about the singularity.
3. Moments of P_1 (Lemma on moments) by radial quadrature.
4. Sharpness curve Q(eps) at m = 2, s = 1 for f_eps(y) = |y|^{-1} g(eps log|y|), g(tau) = (1-|tau|)_+;
   printed rounded DOWN to 4 decimals (the table of Appendix A.2), with 7 decimals in brackets.
5. Constants of the sphere theorem and of the density form; the uniform sphere at s = 1.
"""
import math
import warnings

import mpmath as mp
import numpy as np
from scipy.integrate import IntegrationWarning, quad
from scipy.optimize import minimize_scalar

mp.mp.dps = 30
# quad reports round-off warnings for the integrable singularity rho^{1-s} at the centre of the polar
# coordinates; the printed comparisons with the closed forms are the actual check.
warnings.simplefilter("ignore", IntegrationWarning)


def rho(m, s):
    return mp.gamma((m - s) / 2) * mp.gamma(mp.mpf(m + 1) / 2) / (mp.gamma(mp.mpf(m) / 2) * mp.gamma((m + 1 - s) / 2))


def floor_dec(x, k):
    return mp.floor(x * 10 ** k) / 10 ** k


def N0(m, s):
    return mp.pi ** (mp.mpf(m + 1) / 2) * mp.gamma(s / 2) / (mp.gamma(mp.mpf(m) / 2) * mp.gamma((s + 1) / 2))


print("== 1. closed forms (decimals rounded down) ==")
for m, s, k in [(2, 1, 4), (2, 1.25, 4), (2, 1.5, 4), (2, 1.75, 4), (2, 1.9, 3),
                (1, 0.5, 4), (1, 0.75, 4), (1, 0.9, 4), (1, 0.99, 3), (3, 1, 4), (3, 2, 4)]:
    s = mp.mpf(s)
    r = rho(m, s)
    c = mp.sqrt(1 + r ** 2)
    print(f"m={m} s={float(s):<5} rho={mp.nstr(r, 13):<16} floor={mp.nstr(floor_dec(r, k), 8):<9}"
          f" (1+rho^2)^1/2={mp.nstr(c, 13):<16} floor={mp.nstr(floor_dec(c, k), 8)}")
print("rho_2(1) - pi/2 =", mp.nstr(rho(2, 1) - mp.pi / 2, 3), "; rho_3(1) - 4/pi =", mp.nstr(rho(3, 1) - 4 / mp.pi, 3))
print("(1+pi^2/4)^1/2 =", mp.nstr(mp.sqrt(1 + mp.pi ** 2 / 4), 15))
for m, s in [(2, 1), (1, 0.5), (2, 1.5)]:
    s = mp.mpf(s)
    print(f"N0({m},{float(s)}) = {mp.nstr(N0(m, s), 12)},  c_F = N0/rho = {mp.nstr(N0(m, s) / rho(m, s), 12)}")
print("N0(2,1) - pi^2 =", mp.nstr(N0(2, 1) - mp.pi ** 2, 3), ";  c_F(2,1) - 2pi =", mp.nstr(N0(2, 1) / rho(2, 1) - 2 * mp.pi, 3))
for m in (1, 2, 3):
    coef = 2 * mp.gamma(mp.mpf(m + 1) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(m) / 2))
    eps = mp.mpf("1e-6")
    print(f"m={m}: (m-s) rho_m(s) at m-s=1e-6: {mp.nstr(eps * rho(m, m - eps), 10)}; predicted {mp.nstr(coef, 10)}")


def cF_quad(m, s):
    """c_F = -e_1 . H(e_1, 0), the field at e_1 of |w|^{s-m} dw on R^m, in polar coordinates w = e_1 + r*xi.

    After the angular integration the radial integrand is O(r^{-2}) at infinity, so the integral converges
    absolutely and agrees with the limit over balls about 0 used in the paper."""
    def dens(r, c):
        q = 1 + 2 * r * c + r * r
        return q ** ((s - m) / 2) if q > 0 else 0.0
    if m == 1:
        def J(r):
            return dens(r, 1.0) - dens(r, -1.0)
    else:
        area = 2 * math.pi ** ((m - 1) / 2) / math.gamma((m - 1) / 2)

        def J(r):
            def f(p):
                return math.cos(p) * math.sin(p) ** (m - 2) * dens(r, math.cos(p))
            return area * quad(f, 0, math.pi, epsabs=0, epsrel=1e-13, limit=500)[0]
    return -sum(quad(lambda r: r ** (m - 1 - s) * J(r), a, b, epsabs=0, epsrel=1e-12, limit=500)[0]
                for a, b in [(0, 1), (1, 2), (2, math.inf)])


print("c_F by direct quadrature of the in-plane field vs the closed form N0/rho:")
for m, s in [(1, 0.5), (1, 0.9), (2, 1.0), (2, 1.5), (2, 1.9), (3, 1.0), (3, 2.5)]:
    q = cF_quad(m, s)
    c = float(N0(m, mp.mpf(s)) / rho(m, mp.mpf(s)))
    print(f"  m={m} s={s:<4} quadrature {q:.13f}  closed form {c:.13f}  rel. diff {abs(q - c) / c:.1e}")


def P(v, t, m, s):
    a = m + 1 - s
    c = math.gamma((m + a) / 2) / (math.pi ** (m / 2) * math.gamma(a / 2))
    return c * t ** a * (v * v + t * t) ** (-(m + a) / 2)


print("\n== 2. kernel identities (I0)-(I2), m = 2, polar coordinates about v = w ==")
for s, w, t in [(1.0, (0.7, 0.2), 0.5), (1.5, (0.3, -1.1), 1.3), (1.9, (2.0, 0.5), 0.4), (0.6, (0.5, 0.5), 0.8)]:
    w = np.array(w)

    def integrand(rr, ph, which):
        e = np.array([math.cos(ph), math.sin(ph)])
        v = w + rr * e
        pv = P(math.hypot(*v), t, 2, s)
        if which == 0:
            return pv * rr ** (1 - s) * rr
        if which in (1, 2):
            return pv * (-e[which - 1]) * rr ** (-s) * rr
        return pv * np.dot(v, -e) * rr ** (-s) * rr

    def I(which):
        inner = lambda ph: quad(integrand, 0, 1, args=(ph, which), limit=200, epsabs=1e-13, epsrel=1e-12)[0] + \
            quad(integrand, 1, np.inf, args=(ph, which), limit=200, epsabs=1e-13, epsrel=1e-12)[0]
        return quad(inner, 0, 2 * math.pi, limit=200, epsabs=1e-12, epsrel=1e-11)[0]

    q = float(w @ w) + t * t
    i0, i1x, i1y, i2 = I(0), I(1), I(2), I(3)
    print(f"s={s} w=({w[0]}, {w[1]}) t={t}: I0 {i0:.12f} vs {q ** ((1 - s) / 2):.12f};"
          f" I1 ({i1x:.10f},{i1y:.10f}) vs ({w[0] * q ** (-(s + 1) / 2):.10f},{w[1] * q ** (-(s + 1) / 2):.10f});"
          f" I2 {i2:.10f} vs {-t * t * q ** (-(s + 1) / 2):.10f}")

print("\n== 3. moments of P_1: int P_1 |v| = rho_m(s), int P_1 |v|^-1 = rho (m-s)/(m-1) ==")
for m, s in [(2, 1.0), (2, 1.5), (3, 1.0), (3, 2.5), (1, 0.5)]:
    area = 2 * math.pi ** (m / 2) / math.gamma(m / 2)
    mom = lambda g: area * quad(lambda r: P(r, 1.0, m, s) * r ** (m - 1 + g), 0, np.inf, limit=200)[0]
    line = f"m={m} s={s}: int P_1 = {mom(0):.12f}, int P_1|v| = {mom(1):.12f} (rho = {float(rho(m, mp.mpf(s))):.12f})"
    if m >= 2:
        line += f", int P_1|v|^-1 = {mom(-1):.12f} (pred {float(rho(m, mp.mpf(s))) * (m - s) / (m - 1):.12f})"
    print(line)

print("\n== 4. sharpness curve Q(eps), m = 2, s = 1 (limit pi/2 = 1.5707963); rounded down, 7 decimals in brackets ==")
g = lambda tau: max(0.0, 1.0 - abs(tau))


def trunc(x, k=4):
    return f"{math.floor(x * 10 ** k) / 10 ** k:.{k}f}"



for eps in [1, 0.5, 0.25, 0.1, 0.05, 0.02]:
    U = 1.0 / eps

    def F_abs(logr):
        # Gauss's law in the plane: |F_eps(r)| = mu_eps(B_r)/r = (2 pi / r) int_{-inf}^{log r} g(eps u) e^u du
        top = min(logr, U)
        if top <= -U:
            return 0.0
        val = quad(lambda u: g(eps * u) * math.exp(u - logr), -U, top, points=[0.0] if -U < 0 < top else None,
                   limit=400, epsabs=1e-13)[0]
        return 2 * math.pi * val

    def N_axis(logt):
        tt = math.exp(logt)
        return 2 * math.pi * quad(lambda u: g(eps * u) * tt * math.exp(u) / (math.exp(2 * u) + tt * tt), -U, U,
                                  points=[0.0, logt] if -U < logt < U else [0.0], limit=400, epsabs=1e-13)[0]

    def maximize(fun, lo, hi):
        xs = np.linspace(lo, hi, 401)
        vals = [fun(x) for x in xs]
        i = int(np.argmax(vals))
        res = minimize_scalar(lambda x: -fun(x), bounds=(xs[max(i - 1, 0)], xs[min(i + 1, 400)]), method="bounded",
                              options={"xatol": 1e-10})
        return max(-res.fun, vals[i])

    Fm = maximize(F_abs, -U, U + 3)
    Nm = maximize(N_axis, -U - 3, U + 3)
    print(f"eps={eps:<5} max|F_eps| = {trunc(Fm)} [{Fm:.7f}] (-> 2pi)  max_t N_eps(0,t) = {trunc(Nm)} [{Nm:.7f}] (-> pi^2)"
          f"  Q = {trunc(Nm / Fm)} [{Nm / Fm:.7f}]")

print("\n== 5. constants ==")
far = mp.sqrt(2) * (5 + 4 / mp.e)
print("sphere theorem: far part sqrt2(5+4/e) =", mp.nstr(far, 12), "; total 1 + 9 + far =", mp.nstr(10 + far, 12))


def C1(d, s):
    return mp.mpf(7) / 3 * 4 ** s + 8 * max(1, s) * 4 ** (d + 1) + (s + 1) * max(1, s) * 2 ** s


def c2(d, s):
    return d * 2 ** (s + 1) / (d - s - 1)


for d, s in [(3, 1), (3, 1.5), (4, 2)]:
    s = mp.mpf(s)
    print(f"C1({d},{float(s)}) = {mp.nstr(C1(d, s), 10)},  c2({d},{float(s)}) = {mp.nstr(c2(d, s), 10)}")
gR = lambda R: 1 / R + (R * R - 1) / (2 * R * R) * mp.log((R + 1) / (R - 1))
R6 = mp.mpf(6) / 5
print("uniform sphere, s = 1: g(6/5) = 5/6 + (11/72) log 11 =", mp.nstr(gR(R6), 12),
      "; check", mp.nstr(mp.mpf(5) / 6 + mp.mpf(11) / 72 * mp.log(11), 12))
Rstar = mp.findroot(lambda R: mp.diff(gR, R), 1.2)
print("max_{R>1} g(R) =", mp.nstr(gR(Rstar), 12), "at R =", mp.nstr(Rstar, 12))
