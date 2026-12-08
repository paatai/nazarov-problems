#!/usr/bin/env python3
"""Paper audit 1 (v2): independent checks, written without reusing code/check_spiral.py.

1. The model function F of (6.3) at L = 1e12, computed by quadrature in the angle theta (no arclength inversion),
   at three points of the arm and y in {-1/2, 0, 1/2}: drift <X,t0>/v and normal component <X,n0>
   (sign of (T2): X should point OUT of the strip at y = +-1/2).
2. Constants of Lemmas 6.6, 6.8, 6.9, Remark 6.12, Remark 6.13, Theorem D and Corollary 1.1.
"""
import mpmath as mp

mp.mp.dps = 45
pi = mp.pi


def setup(L):
    L = mp.mpf(L)
    g = 2 * mp.sqrt(mp.log(L))
    b = g / (2 * pi)
    rin, rout = L ** mp.mpf('0.25'), mp.sqrt(g * L / pi)
    v = 1 / mp.sqrt(g * L)
    return L, g, b, rin, rout, v


def S(u, b):  # antiderivative of b*sqrt(1+u^2)
    return b / 2 * (u * mp.sqrt(1 + u * u) + mp.asinh(u))


def model_at(L, theta0, y, win=12):
    L, g, b, rin, rout, v = setup(L)
    P = lambda th: b * th * mp.expj(th)
    dP = lambda th: b * (1 + 1j * th) * mp.expj(th)
    p0 = P(theta0)
    t0 = -dP(theta0) / abs(dP(theta0))      # arclength runs inwards (theta decreasing)
    n0 = 1j * t0
    z = p0 + y * n0
    S0 = S(theta0, b)
    dth = win / (b * mp.sqrt(1 + theta0 ** 2))

    def integrand(th, which):
        p = P(th)
        ds = b * mp.sqrt(1 + th * th)
        s_minus_s0 = S0 - S(th, b)                 # s(theta) - s(theta0)
        dpsi = b * b / 3 * (th ** 3 - theta0 ** 3)
        Th = z * mp.conj(p - p0) - (abs(p) ** 2 - abs(p0) ** 2) / 2 + 1j * dpsi
        w = mp.exp(-v * s_minus_s0 + Th) * ds
        return w if which == 0 else -w * mp.conj(z - p)

    pts = [theta0 - dth + k * dth / 6 for k in range(13)]
    Fflat = mp.quad(lambda th: integrand(th, 0), pts)
    Fsharp = mp.quad(lambda th: integrand(th, 1), pts)
    gradU = mp.conj(Fsharp / Fflat)            # nabla U_F (as a complex number)
    X = -gradU
    drift = mp.re(X * mp.conj(t0)) / v
    normal = mp.re(X * mp.conj(n0))
    return drift, normal, abs(Fflat) * mp.exp(-y * y / 2), v


def main():
    L, g, b, rin, rout, v = setup(10 ** 12)
    print("1. Model function at L = 1e12 (window |s - s0| <= 12, quadrature in theta)")
    th_out, th_in = rout / b, rin / b
    for name, th in [("near outer end", th_out * (1 - mp.mpf('1e-9'))), ("middle", (th_out + th_in) / 2),
                     ("near inner end", th_in * (1 + mp.mpf('1e-3')))]:
        for y in [-0.5, 0, 0.5]:
            d, nrm, _, _ = model_at(10 ** 12, th, mp.mpf(y))
            print(f"  {name:15s} theta={mp.nstr(th, 8):>12s} y={y:+.1f}: <X,t0>/v = {mp.nstr(d, 8)}, <X,n0> = {mp.nstr(nrm, 8)}")
    print("  (<X,n0> > 0 at y = +1/2 and < 0 at y = -1/2: X points OUT of the strip across its long sides.)")

    print("\n2. Constants")
    f1 = lambda s: (s * s / 4 + abs(s) ** 3 / 6) * mp.exp(mp.mpf('0.01') * abs(s) - mp.mpf('0.495') * s * s)
    f2 = lambda s: (mp.mpf('0.834') * abs(s) ** 3 + s * s / 4) * mp.exp(mp.mpf('0.01') * abs(s) - mp.mpf('0.495') * s * s)
    print("  Lemma 6.6 integral:", mp.nstr(2 * mp.quad(f1, [0, 5, mp.inf]), 10), "(<= 1.4)")
    print("  Lemma 6.8 integral:", mp.nstr(2 * mp.quad(f2, [0, 5, mp.inf]), 10), "(<= 4.12)")
    print("  Lemma 6.8: (4.12/51.2 + 1/20)/2.2 =", mp.nstr((mp.mpf('4.12') / mp.mpf('51.2') + mp.mpf(1) / 20) / mp.mpf('2.2'), 8))
    G = lambda x: (1 + x) ** 2 * mp.exp(mp.mpf('0.36') * x - x * x / 2)
    xm = mp.findroot(lambda x: 2 / (1 + x) + mp.mpf('0.36') - x, 1.2)
    sG = mp.nsum(lambda i: G(i), [1, mp.inf]); sG1 = mp.nsum(lambda i: (i + 1) * G(i), [1, mp.inf])
    M = G(xm)
    s28 = 4 * M + 2 * (M + sG - G(1)); s77 = 8 * M + 2 * (3 * M + (sG1 - 2 * G(1)) + (sG - G(1)))
    print(f"  Lemma 6.9: argmax G = {mp.nstr(xm, 8)}, max G = {mp.nstr(M, 9)}, sums {mp.nstr(s28, 7)} (<= 28), {mp.nstr(s77, 7)} (<= 77)")
    # Remark 6.12
    v_max = mp.mpf('0.01')
    Jtr_min = mp.quad(lambda s: mp.exp(-v_max * s - s * s / 2), [0, mp.inf])        # C -> 0, v = 0.01
    Jtr_max = mp.sqrt(2 * pi) * mp.exp(v_max ** 2 / 2)                                 # C -> infinity
    Jmin = Jtr_min - mp.mpf('0.0034')
    print(f"  Remark 6.12: J^tr in [{mp.nstr(Jtr_min, 7)}, {mp.nstr(Jtr_max, 7)}], |J| >= {mp.nstr(Jmin, 6)} (>= 1.23)")
    # worst case of Re(e^zeta / J): |zeta| <= 0.01, |J - J^tr| <= 0.0034, J^tr <= Jtr_max
    worst = mp.inf
    for a in [k * pi / 16 for k in range(32)]:
        zeta = mp.mpf('0.01') * mp.expj(a)
        for c in [k * pi / 16 for k in range(32)]:
            J = Jtr_max + mp.mpf('0.0034') * mp.expj(c)
            worst = min(worst, mp.re(mp.exp(zeta) / J))
    print(f"  Remark 6.12: min Re(e^zeta/J) over the grid = {mp.nstr(worst, 6)} (>= 0.389)")
    bound = 1.107 * v_max + mp.exp(mp.mpf('0.02') - mp.mpf('0.5')) / mp.mpf('1.23')
    print(f"  Remark 6.12: |v + Xi| <= 1.107 v + e^(0.02 - 1/2)/1.23 = {mp.nstr(bound, 6)} (<= 0.52), at C = 1, v <= 0.01")
    print(f"  Remark 6.12: perturbation 1.22/(1.229*20) v = {mp.nstr(mp.mpf('1.22') / (mp.mpf('1.229') * 20), 6)} v (<= 0.05 v)")
    print(f"  Remark 6.12: 1.22*0.3 = {1.22 * 0.3:.3f} < 0.389, so the bound is negative when v < 0.3 e^(-C^2/2)")
    # Remark 6.13
    kb = mp.mpf('0.002')
    print(f"  Remark 6.13: 2/(0.9/(1+kb/2)) = {mp.nstr(2 / (mp.mpf('0.9') / (1 + kb / 2)), 6)} ('about 2.23'), length factor 1 - kb/2 = {mp.nstr(1 - kb / 2, 6)} ('about 0.99')")
    # balancing statement of Section 1.3
    print(f"  Section 1.3: at v = (gL)^(-1/2), (6L/v)/(v g L^2/pi) = 6 pi = {mp.nstr(6 * pi, 6)} (the two costs are of the same order, not equal)")
    print(f"  Section 1.3: optimal v = sqrt(6 pi)(gL)^(-1/2) would give total 2 sqrt(6/pi) = {mp.nstr(2 * mp.sqrt(6 / pi), 6)} times sqrt(g) L^(3/2), vs 6 + 1/pi = {mp.nstr(6 + 1 / pi, 6)}")
    # Theorem D and Corollary 1.1
    R = mp.mpf('5e11'); Lr = 2 * R + 2 * mp.sqrt(R)
    q = (mp.log(R) + mp.log(2) + mp.mpf('1.5e-6')) / mp.log(R)
    print(f"  Theorem D: log L <= {mp.nstr(mp.log(Lr), 12)} <= {mp.nstr(mp.log(R) + mp.log(2) + mp.mpf('1.5e-6'), 12)}; ratio {mp.nstr(q, 10)}, 4th root {mp.nstr(q ** 0.25, 10)}")
    print(f"  Theorem D: 4(6+1/pi)*1.0064*(1+2.2e-6) = {mp.nstr(4 * (6 + 1 / pi) * mp.mpf('1.0064') * (1 + mp.mpf('2.2e-6')), 10)}")
    print(f"  Corollary 1.1: 26 R1^1.5 (log R1)^0.25 / (2^1.5 (log 2)^0.25) = {mp.nstr(26 * R ** 1.5 * mp.log(R) ** 0.25 / (2 ** mp.mpf(1.5) * mp.log(2) ** 0.25), 8)}")
    g_R = 2 * mp.sqrt(mp.log(Lr))
    print(f"  Theorem D: 2(lambda(L) - R) >= 2 sqrt R - pi sqrt(L)/g - 4g - 1 = {mp.nstr(2 * mp.sqrt(R) - pi * mp.sqrt(Lr) / g_R - 4 * g_R - 1, 8)} > 0 at R = 5e11")


if __name__ == "__main__":
    main()
