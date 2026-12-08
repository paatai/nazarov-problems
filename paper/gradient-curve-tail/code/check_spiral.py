#!/usr/bin/env python3
"""Checks of the numerical constants of Section 6 (Theorem D), in 40-digit arithmetic.

  Part A  Lemma 6.3:       the conditions (C1)-(C13) at L = 1e12 (the table after Lemma 6.3) and on a grid up to 1e300.
  Part B  Sections 6.3-6.5: one-dimensional constants.
  Part C  Lemmas 6.6, 6.8 and Theorem 6.10: the arithmetic, at the worst values allowed by (C1)-(C13).
  Part D  Remark 6.12:     the end of the arm.
  Part E  Lemma 6.11 and the proof of Theorem D.
  Part F  Evidence only:   the identity of Lemma 6.7 and the drift of F at L = 1e12, by quadrature on a window.
  Part G  Evidence only:   the Stirling bound (6.6) on a grid.

Run as:  nice -n 10 python3 check_spiral.py > check_spiral.txt
"""
import mpmath as mp

mp.mp.dps = 40
pi, e = mp.pi, mp.e
M = mp.mpf


def params(L):
    L = M(L)
    x = mp.log(L)
    g = 2 * mp.sqrt(x)
    b = g / (2 * pi)
    rin, rout = L ** M('0.25'), mp.sqrt(g * L / pi)
    v = (g * L) ** M('-0.5')
    sc, eta, a = 2 * g, L ** -2, 3 * g / 2
    th_in, th_out = rin / b, rout / b
    kb = (1 + th_in ** -2) / rin
    kpb = b * (1 + 4 * th_in ** -2) / rin ** 3
    eps2 = kb ** 2 * sc ** 2 / 3 + kb / 2
    eps1 = v * g / (4 * pi) * mp.log(rout / rin)
    g1 = g * (1 - g ** 2 / (32 * rin ** 2))
    Om = 170 * g ** 2 * e ** (M('0.36') * (g - 1) - (g - 1) ** 2 / 2)
    S2 = 2 * (L + 2 * a + 3) * (3 * L + 2 * a + 2) * (a + 1) ** 2 * e ** (M('0.36') * (a - M(1.5)) - (a - M(1.5)) ** 2)
    epsh = 60 * eta * (rout + M(4.5)) + S2
    eps0 = 2 * mp.quad(lambda s: e ** (v * s - s * s / 2), [sc, sc + 10, mp.inf])
    Fp = lambda u: b / 2 * (u * mp.sqrt(1 + u * u) + mp.asinh(u))
    Larm = Fp(th_out) - Fp(th_in)
    return dict(L=L, x=x, g=g, b=b, rin=rin, rout=rout, v=v, sc=sc, eta=eta, a=a, th_in=th_in, th_out=th_out, kb=kb,
                kpb=kpb, eps2=eps2, eps1=eps1, g1=g1, Om=Om, S2=S2, epsh=epsh, eps0=eps0, Larm=Larm, Fp=Fp)


def conditions(P):
    g, rin, rout, v, a = P['g'], P['rin'], P['rout'], P['v'], P['a']
    return [
        ('C1  g >= 10', g, g >= 10),
        ('C2  kbar <= 0.002', P['kb'], P['kb'] <= M('0.002')),
        ('C3  eps2 <= 0.01', P['eps2'], P['eps2'] <= M('0.01')),
        ('C4  v <= 0.01', v, v <= M('0.01')),
        ('C5  g/rho_in <= 0.3', g / rin, g <= M('0.3') * rin),
        ('C5  g^3/(16 rho_in^2) <= 1', g ** 3 / (16 * rin ** 2), g ** 3 <= 16 * rin ** 2),
        ('C6  theta_in >= 10', P['th_in'], P['th_in'] >= 10),
        ('C7  eps1 <= 0.01', P['eps1'], P['eps1'] <= M('0.01')),
        ('C8  51.2 kbar\'/v <= 1', M('51.2') * P['kpb'] / v, M('51.2') * P['kpb'] <= v),
        ('C9  log(20 Omegabar/v) <= 0', mp.log(20 * P['Om'] / v), 20 * P['Om'] <= v),
        ('C10 log(20 eps_h/v) <= 0', mp.log(20 * P['epsh'] / v), 20 * P['epsh'] <= v),
        ('C11 log eps0 <= log 1e-40', mp.log(P['eps0']), P['eps0'] <= M('1e-40')),
        ('C12 (3g/2+1.5)/rho_out <= 1e-4', (a + M(1.5)) / rout, (a + M(1.5)) / rout <= M('1e-4')),
        ('C13 ((rho_out+3g/2)^2+1)/rho_out^2 - 1 <= 1e-3', ((rout + a) ** 2 + 1) / rout ** 2 - 1,
         (rout + a) ** 2 + 1 <= M('1.001') * rout ** 2),
    ]


def part_a():
    print("Part A (Lemma 6.3: the conditions (C1)-(C13))")
    P = params(M(10) ** 12)
    for k in ['g', 'b', 'rin', 'rout', 'v', 'th_in', 'th_out', 'kb', 'kpb', 'eps2', 'eps1', 'g1', 'Larm']:
        print(f"  {k:6s} = {mp.nstr(P[k], 12)}")
    print(f"  log Omegabar = {mp.nstr(mp.log(P['Om']), 8)},  log(v/20) = {mp.nstr(mp.log(P['v'] / 20), 8)}")
    print(f"  log(60 eta (rho_out+4.5)) = {mp.nstr(mp.log(60 * P['eta'] * (P['rout'] + 4.5)), 8)},  "
          f"log S2bar = {mp.nstr(mp.log(P['S2']), 8)}")
    print(f"  L - pi sqrt(L)/g = {mp.nstr(P['L'] - pi * mp.sqrt(P['L']) / P['g'], 16)} <= L_arm <= L")
    print("  values at L = 1e12 (the table after Lemma 6.3):")
    for name, val, ok in conditions(P):
        print(f"    {name:46s} {mp.nstr(val, 6):>14s}  {'OK' if ok else 'FAIL'}")
    exps = [12 + M('0.002') * i for i in range(1001)] + [14 + M('0.05') * i for i in range(1, 5721)]
    allok, worst = True, {}
    for ex in exps:
        Q = params(M(10) ** ex)
        for name, val, ok in conditions(Q):
            allok &= bool(ok)
    print(f"  all conditions hold on the grid L = 10^12 ... 10^300 ({len(exps)} points): {allok}")
    # the monotone quantities of the proof of Lemma 6.3, as functions of x = log L
    print("  the monotone quantities of the proof, at x = log L = 27.63, 30, 50, 100, 690:")
    for x in [mp.log(M(10) ** 12), 30, 50, 100, 690]:
        x = M(x)
        g = 2 * mp.sqrt(x)
        q9 = mp.log(3400) + M('2.5') * mp.log(g) + M('1.36') * g - M('0.86') - M(3) / 8 * g * g
        t10a = 1200 * (g / (mp.sqrt(pi) * e ** x) + M('4.5') * mp.sqrt(g) * e ** (-M('1.5') * x))
        t10b = 40 * mp.sqrt(g) * e ** (x / 2) * (e ** x + 3 * g + 3) * (3 * e ** x + 3 * g + 2) * (3 * g / 2 + 1) ** 2 \
            * e ** (-9 * x + M('10.08') * mp.sqrt(x) - M('2.79'))
        c8 = M('51.2') / (2 * pi) * g ** M('1.5') * e ** (-x / 4) * (1 + 4 * (g / (2 * pi * e ** (x / 4))) ** 2)
        print(f"    x={mp.nstr(x, 5):>7s}: log(20 Om/v) = {mp.nstr(q9, 6):>10s}, 20 eps_h/v <= {mp.nstr(t10a + t10b, 4):>10s},"
              f" 51.2 kbar'/v = {mp.nstr(c8, 5)}")


def part_b():
    print("\nPart B (one-dimensional constants)")
    w = lambda s: e ** (M('0.01') * abs(s) - M('0.495') * s * s)
    I = lambda f: 2 * mp.quad(lambda s: w(s) * f(s), [0, 3, 8, mp.inf])
    C1 = I(lambda s: s ** 2 / 4 + s ** 3 / 6)
    Cchi = I(lambda s: M('0.834') * s ** 3 + s ** 2 / 4)
    print(f"  C_1 = int e^(0.01|s|-0.495 s^2)(s^2/4+|s|^3/6) ds = {mp.nstr(C1, 10)}  (<= 1.4: {C1 <= M('1.4')})")
    print(f"  C_chi = int e^(0.01|s|-0.495 s^2)(0.834|s|^3+s^2/4) ds = {mp.nstr(Cchi, 10)}  (<= 4.12: {Cchi <= M('4.12')})")
    kb = M('0.002')
    A3 = M(1) / 2 + (2 + kb / 2) / 6
    print(f"  1/2 + (2+kbar/2)/6 at kbar = 0.002: {mp.nstr(A3, 10)}  (<= 0.834: {A3 <= M('0.834')})")
    print(f"  sqrt(2 pi) e^(-1/8) = {mp.nstr(mp.sqrt(2 * pi) * e ** (-M(1) / 8), 10)};  sqrt(2 pi) e^(0.01^2/2) = "
          f"{mp.nstr(mp.sqrt(2 * pi) * e ** (M('0.0001') / 2), 10)};  sqrt(2 pi/0.99) = {mp.nstr(mp.sqrt(2 * pi / M('0.99')), 10)}")
    print(f"  2 sqrt(pi)/10 = {mp.nstr(2 * mp.sqrt(pi) / 10, 10)} (<= 0.36);  e^(0.01+sqrt(pi)/10+1/8) = "
          f"{mp.nstr(e ** (M('0.01') + mp.sqrt(pi) / 10 + M(1) / 8), 10)} (<= 1.367);  2.01*1.367 = {mp.nstr(M('2.01') * M('1.367'), 8)}")
    i8 = mp.quad(lambda t: (1 + t) ** 2 * e ** (-8 * t), [0, mp.inf])
    print(f"  Lemma 6.5(c): int_0^oo (1+w)^2 e^(-8w) dw = {mp.nstr(i8, 10)} (<= 0.161);  2.75*90*int = {mp.nstr(M('2.75') * 90 * i8, 6)}"
          f" (<= 39.9);  (165 + 2.734/g^2) at g = 10: {mp.nstr(165 + M('2.734') / 100, 6)} (<= 170)")
    print(f"  Lemma 6.4(c): (2/pi) sqrt(0.85) (2/1.005) = {mp.nstr(2 / pi * mp.sqrt(M('0.85')) * 2 / M('1.005'), 10)} (>= 1)")
    print(f"  Lemma 6.4(d): 2 (pi/3) 1.005 1.5 = {mp.nstr(2 * pi / 3 * M('1.005') * M('1.5'), 8)} (<= 3.2);  9 pi = {mp.nstr(9 * pi, 8)} (<= 30);"
          f"  3.2 R (2R/g + 1.17) = 6.4 R^2/g + {mp.nstr(M('3.2') * M('1.17'), 6)} R <= 30 R (R/g + 1)")
    G = lambda t: (1 + t) ** 2 * e ** (M('0.36') * t - t * t / 2)
    tm = mp.findroot(lambda t: 2 / (1 + t) + M('0.36') - t, 1.2)
    sG = mp.nsum(lambda m: G(m), [1, mp.inf])
    sG1 = mp.nsum(lambda m: (m + 1) * G(m), [1, mp.inf])
    print(f"  G(t) = (1+t)^2 e^(0.36t-t^2/2): argmax {mp.nstr(tm, 8)}, max {mp.nstr(G(tm), 8)} (<= 3.6351: {G(tm) <= M('3.6351')}),"
          f" G(1) = {mp.nstr(G(1), 8)}, sum_(m>=1) G(m) = {mp.nstr(sG, 8)}, sum_(m>=1) (m+1) G(m) = {mp.nstr(sG1, 8)}")
    ca = 4 * M('3.6351') + 2 * (M('3.6351') + sG - G(1))
    cb = 8 * M('3.6351') + 2 * (3 * M('3.6351') + sG1 - 2 * G(1) + sG - G(1))
    print(f"  lattice bounds: {mp.nstr(ca, 8)} (<= 28: {ca <= 28}), {mp.nstr(cb, 8)} (<= 77: {cb <= 77});  28(2r+1)+154 <= 60(r+4) for r >= 0")
    print(f"  e^0.188 = {mp.nstr(e ** M('0.188'), 8)} (<= 1.22);  sqrt(pi)/10*(1+1e-4) + 0.01 = "
          f"{mp.nstr(mp.sqrt(pi) / 10 * (1 + M('1e-4')) + M('0.01'), 8)} (<= 0.188);  3 sqrt(pi) 1.0001 = {mp.nstr(3 * mp.sqrt(pi) * M('1.0001'), 8)} (<= 5.32)")
    T = lambda t, L: (L + 2 * t) * (3 * L + 2 * t + 2) * (t + 2) ** 2 * e ** (M('0.36') * t - t * t)
    rat = max(T(t + 1, M(10) ** 12) / T(t, M(10) ** 12) for t in [2 + M(k) / 10 for k in range(200)])
    print(f"  tail groups: max over w in [2,22] of T(w+1)/T(w) at L = 1e12: {mp.nstr(rat, 6)} (<= 1/2)")
    ct = -mp.nsum(lambda k: mp.log(1 - e ** (-(1 + mp.log(k)) ** 2)), [2, mp.inf])
    print(f"  c_t = -sum_(k>=2) log(1-e^(-(1+log k)^2)) = {mp.nstr(ct, 8)};  1.06 e^-1 (pi^2/6-1) = "
          f"{mp.nstr(M('1.06') / e * (pi ** 2 / 6 - 1), 8)} (<= 0.26)")
    return C1, Cchi


def part_c(C1, Cchi):
    print("\nPart C (Lemmas 6.6, 6.8 and Theorem 6.10, worst case under (C1)-(C13))")
    kb, vmax = M('0.002'), M('0.01')
    dJ = M('1.4') * kb + vmax / 20 + M('1e-40')
    J0lo = mp.sqrt(2 * pi) * e ** (-M(1) / 8)
    print(f"  |J - J_0| <= 1.4 kbar + Omegabar + eps0 <= {mp.nstr(dJ, 6)} (<= 0.0034);  |J| >= {mp.nstr(J0lo - dJ, 8)} (>= 2.20);"
          f"  e^(-1/8) 2.20 = {mp.nstr(e ** (-M(1) / 8) * M('2.2'), 8)} (>= 1.94)")
    xi = (M('4.12') / M('51.2') + M(1) / 20) / M('2.2')
    print(f"  |Xi|/v <= (4.12/51.2 + 1/20)/2.2 = {mp.nstr(xi, 8)} (<= 0.06)")
    R = 1 / kb
    lo_f, hi_f = R / (R + M(1) / 2), R / (R - M(1) / 2)
    print(f"  R_*/(R_*+y) in [{mp.nstr(lo_f, 8)}, {mp.nstr(hi_f, 8)}] for R_* >= 500, |y| <= 1/2")
    dlo, dhi = lo_f * (1 - M('0.06')), hi_f * (1 + M('0.06'))
    print(f"  model drift in [{mp.nstr(dlo, 6)} v, {mp.nstr(dhi, 6)} v] (within [0.939 v, 1.062 v])")
    up = (R + M(1) / 4) / (R + M(1) / 2) - hi_f * M('0.06') * vmax
    dn = (R - M(1) / 4) / (R - M(1) / 2) - hi_f * M('0.06') * vmax
    print(f"  normal push of the model at y = 1/2: >= {mp.nstr(up, 8)};  at y = -1/2: >= {mp.nstr(dn, 8)} (>= 0.998)")
    yfun = lambda y: y * (2 * R + y) / (R + y)
    print(f"  |y(2R_*+y)/(R_*+y)| <= {mp.nstr(max(abs(yfun(-M(1) / 2)), abs(yfun(M(1) / 2))), 8)} on |y| <= 1/2;"
          f"  |grad U_F| <= {mp.nstr(M('1.062') * vmax + yfun(-M(1) / 2) * -1 + hi_f * M('0.06') * vmax, 8)} (<= 1.02)")
    eh = vmax / 20
    pert = M('1.02') * M('1.22') / (M('1.94') - M('1.22') * eh)
    print(f"  |h^flat| <= 1.22 eps_h <= {mp.nstr(M('1.22') * eh, 6)} e^(-v s0);  perturbation <= {mp.nstr(pert, 6)} eps_h"
          f" <= {mp.nstr(pert / 20, 6)} v (<= 0.6417 eps_h <= 0.033 v)")
    print(f"  drift of f in [{mp.nstr(M('0.939') - M('0.033'), 4)} v, {mp.nstr(M('1.062') + M('0.033'), 4)} v] within [0.9 v, 1.1 v];"
          f"  push >= {mp.nstr(M('0.998') - M('0.033') * vmax, 6)} (>= 0.99)")
    print(f"  upper bound |F^flat| <= e^(-v s0)(sqrt(2pi) e^(v^2/2) + 0.0034) = {mp.nstr(mp.sqrt(2 * pi) * e ** (vmax ** 2 / 2) + M('0.0034'), 6)}"
          f" e^(-v s0);  log(2.511 + 0.00061) = {mp.nstr(mp.log(M('2.51161')), 6)} (< 1)")


def part_d():
    print("\nPart D (Remark 6.12: s_a = C fixed, z = p(C))")
    vmax = M('0.01')
    Jlo = mp.quad(lambda s: e ** (-vmax * s - s * s / 2), [0, mp.inf])
    Jhi = mp.sqrt(2 * pi) * e ** (vmax ** 2 / 2)
    print(f"  J^tr = int_(-C)^oo e^(-v s - s^2/2) ds in [{mp.nstr(Jlo, 8)}, {mp.nstr(Jhi, 8)}] for C >= 0, 0 < v <= 0.01")
    om = M('0.0034') / Jlo
    re = e ** (-M('0.01')) * mp.cos(M('0.01') + mp.asin(om)) / (1 + om) / Jhi
    print(f"  |J - J^tr| <= 0.0034, |omega| <= {mp.nstr(om, 6)}, |J| >= {mp.nstr(Jlo - M('0.0034'), 6)} (>= 1.23)")
    print(f"  Re(e^(vC+Theta(-C))/J) >= {mp.nstr(re, 8)} e^(-C^2/2) (>= 0.389)")
    rest = (M('4.12') / M('51.2') + M(1) / 20) / M('1.23')
    print(f"  (4.12/51.2 + 1/20)/1.23 = {mp.nstr(rest, 6)} (<= 0.107): model drift <= 1.107 v - 0.389 e^(-C^2/2)")
    xi = e ** (M('0.02')) * e ** (-M(1) / 2) / M('1.23') + rest * vmax
    print(f"  |Xi| <= e^0.02 e^(-1/2)/1.23 + 0.107 v <= {mp.nstr(xi, 6)}, |grad U_F(p(C))| = |v + Xi| <= {mp.nstr(xi + vmax, 6)} (<= 0.52)")
    pert = M('1.22') / (M('1.23') - M('1.22') * vmax / 20)
    print(f"  perturbation <= 1.22 eps_h/1.2294 = {mp.nstr(pert, 6)} eps_h <= {mp.nstr(pert / 20, 6)} v;  with the bound 1.79 instead of 1:"
          f" {mp.nstr(M('1.79') * pert, 6)} eps_h <= {mp.nstr(M('1.79') * pert / 20, 6)} v")
    print(f"  drift of f at p(C) <= (1.107 + 0.05) v - 0.389 e^(-C^2/2) <= 1.22 v - 0.389 e^(-C^2/2)"
          f"  (with the bound 1.79: (1.107 + 0.089) v <= 1.22 v)")


def part_e():
    print("\nPart E (Lemma 6.11 and the proof of Theorem D)")
    print(f"  4.004/pi = {mp.nstr(M('4.004') / pi, 8)} (<= 1.28)")
    P = params(M(10) ** 12)
    g, L, rout = P['g'], P['L'], P['rout']
    print(f"  2(K_0+1) max eta_k^2 <= 2.002 (gL/pi) L^-4 e^10.64 = {mp.nstr(M('2.002') * g * L / pi * L ** -4 * e ** M('10.64'), 4)} (<= 1)")
    print(f"  2.0001 (pi/(gL)) sqrt(g) L^1.5/pi = {mp.nstr(M('2.0001') * mp.sqrt(L / g), 8)} vs 3 sqrt(L/g) = {mp.nstr(3 * mp.sqrt(L / g), 8)}")
    print(f"  log(8 pi (rho_out+1)^2) = {mp.nstr(mp.log(8 * pi * (rout + 1) ** 2), 8)} <= 2 log L = {mp.nstr(2 * mp.log(L), 8)}")
    R0 = M('5e11')
    worst, ok = M(0), True
    rows = []
    N = 4000
    for i in range(N + 1):
        ex = mp.log10(R0) + (300 - mp.log10(R0)) * i / N
        R = M(10) ** ex
        L = 2 * R + 2 * mp.sqrt(R)
        x = mp.log(L)
        g = 2 * mp.sqrt(x)
        lam_R = (2 * mp.sqrt(R) - pi * mp.sqrt(L) / g - 4 * g - 1) / 2
        ok &= lam_R > 0
        B = (6 + 1 / pi) * mp.sqrt(g) * L ** M('1.5') + M('1.28') * g * L * x + M('5.1') * L + 3 * mp.sqrt(L) + 2 * x + 2
        ratio = B / (R ** M('1.5') * mp.log(R) ** M('0.25'))
        worst = max(worst, ratio)
        if i in (0, 1, 40, 400, 2000, N):
            rest = (B - (6 + 1 / pi) * mp.sqrt(g) * L ** M('1.5')) / ((6 + 1 / pi) * mp.sqrt(g) * L ** M('1.5'))
            rows.append(f"    R = 1e{mp.nstr(ex, 6)}: (lambda-R)/sqrt(R) >= {mp.nstr(lam_R / mp.sqrt(R), 5)}, other terms/leading = "
                        f"{mp.nstr(rest, 4)}, B(L)/(R^1.5 (log R)^0.25) = {mp.nstr(ratio, 8)}")
    print("\n".join(rows))
    print(f"  lambda(L) > R on the grid: {ok};  max ratio on the grid = {mp.nstr(worst, 8)} (<= 25.44)")
    LL = 2 * R0 + 2 * mp.sqrt(R0)
    q = 1 + mp.log(2 * (1 + R0 ** M('-0.5'))) / mp.log(R0)
    q_up = mp.ceil(q * 10 ** 9) / 10 ** 9  # rounded up, so that the printed value is an upper bound
    print(f"  at R = 5e11: log L/log R <= {mp.nstr(q_up, 10)} (<= 1.025732: {q <= M('1.025732')}), its 4th root = "
          f"{mp.nstr(q ** M('0.25'), 10)} (<= 1.0064);  1.026^(1/4) = {mp.nstr(M('1.026') ** M('0.25'), 10)}")
    print(f"  (L/(2R))^1.5 - 1 at R = 5e11: {mp.nstr((LL / (2 * R0)) ** M('1.5') - 1, 6)} (<= 2.2e-6)")
    lead = 4 * (6 + 1 / pi) * M('1.0064') * (1 + M('2.2e-6'))
    print(f"  4(6+1/pi) = {mp.nstr(4 * (6 + 1 / pi), 10)};  4(6+1/pi) 1.0064 (1+2.2e-6) = {mp.nstr(lead, 10)} (<= 25.436);"
          f"  25.436 (1+1.2e-4) = {mp.nstr(M('25.436') * (1 + M('1.2e-4')), 8)} (<= 25.44)")
    Cs = 26 * R0 ** M('1.5') * mp.log(R0) ** M('0.25') / (2 ** M('1.5') * mp.log(2) ** M('0.25'))
    print(f"  constant for 2 <= R < 5e11: 26 R0^1.5 (log R0)^0.25 / (2^1.5 (log 2)^0.25) = {mp.nstr(Cs, 6)} (<= 1e19)")


def part_f():
    print("\nPart F (evidence only: the identity of Lemma 6.7 and the drift of F, L = 1e12, window |s-s0| <= 30)")
    mp.mp.dps = 50
    P = params(M(10) ** 12)
    b, v, Fp, th_out = P['b'], P['v'], P['Fp'], P['th_out']
    Fout = Fp(th_out)
    theta = lambda s: mp.findroot(lambda u: Fout - Fp(u) - s, th_out * mp.sqrt(1 - 2 * s / (b * th_out ** 2)))
    pos = lambda th: b * th * mp.expj(th)
    psi = lambda th: b ** 2 / 3 * (th ** 3 - th_out ** 3)
    for s0 in [P['sc'] + 5, M(5) * 10 ** 5, P['Larm'] - P['sc'] - 5]:
        th0 = theta(s0)
        p0 = pos(th0)
        dP = b * mp.expj(th0) * (1 + 1j * th0)
        t0 = -dP / abs(dP)
        n0 = 1j * t0
        kap = -(th0 ** 2 + 2) / (b * (th0 ** 2 + 1) ** M('1.5'))
        Rs = 1 / abs(kap)
        cst = p0 - Rs * n0
        for y in [M(-1) / 2, M(0), M(1) / 2]:
            z = p0 + y * n0
            nodes = [s0 + k for k in range(-30, 31, 2)]
            cache = {}
            # the common factor e^(-v s0 + theta(s0)) is divided out; otherwise the integrand is of size
            # e^(-v s0), up to e^(-3e5), and the quadrature stops on its absolute error tolerance
            lw0 = -v * s0 + z * mp.conj(p0) - abs(p0) ** 2 / 2 + 1j * psi(th0) - abs(z) ** 2 / 2

            def data(s):
                if s not in cache:
                    th = theta(s)
                    p = pos(th)
                    dp = b * mp.expj(th) * (1 + 1j * th)
                    tt = -dp / abs(dp)
                    w = mp.exp(-v * s + z * mp.conj(p) - abs(p) ** 2 / 2 + 1j * psi(th) - abs(z) ** 2 / 2 - lw0)
                    chi = (z - p) * mp.conj(tt) - 1j / Rs * ((z - cst) * mp.conj(p - cst) - Rs ** 2)
                    cache[s] = (w, p, tt, chi)
                return cache[s]
            Fb = mp.quad(lambda s: data(s)[0], nodes)
            Fs = mp.quad(lambda s: -data(s)[0] * mp.conj(z - data(s)[1]), nodes)
            Ichi = mp.quad(lambda s: data(s)[0] * data(s)[3], nodes)
            Y = data(nodes[-1])[0] - data(nodes[0])[0]
            lhs = 1j / Rs * ((z - cst) * Fs + (abs(z - cst) ** 2 - Rs ** 2) * Fb)
            rhs = v * Fb + Y - Ichi
            X = -mp.conj(Fs / Fb)
            A, B = mp.re(X * mp.conj(t0)), mp.re(X * mp.conj(n0))
            Xi = (Y - Ichi) / Fb
            A2 = Rs / (Rs + y) * (v + mp.re(Xi))
            B2 = y * (2 * Rs + y) / (Rs + y) - Rs / (Rs + y) * mp.im(Xi)
            print(f"  s0 = {mp.nstr(s0, 10)}, y = {mp.nstr(y, 2):>4s}: |identity residual|/|F^flat| = {mp.nstr(abs(lhs - rhs) / abs(Fb), 3)},"
                  f" <X,t0>/v = {mp.nstr(A / v, 8)} (formula {mp.nstr(A2 / v, 8)}), <X,n0> = {mp.nstr(B, 8)} (formula {mp.nstr(B2, 8)}),"
                  f" |Xi|/v = {mp.nstr(abs(Xi) / v, 4)}")
        # the bound |chi| <= kbar'(0.834|s|^3 + |y| s^2/2) on the window, with the true kbar'
        worst = M(0)
        for y in [M(-1) / 2, M(1) / 2]:
            z = p0 + y * n0
            for k in range(-40, 41):
                s = s0 + M(k) / 4
                th = theta(s)
                p = pos(th)
                dp = b * mp.expj(th) * (1 + 1j * th)
                tt = -dp / abs(dp)
                chi = (z - p) * mp.conj(tt) - 1j / Rs * ((z - cst) * mp.conj(p - cst) - Rs ** 2)
                sig = abs(s - s0)
                if sig > 0:
                    worst = max(worst, abs(chi) / (P['kpb'] * (M('0.834') * sig ** 3 + abs(y) * sig ** 2 / 2)))
        print(f"    max over the window of |chi|/(kbar'(0.834|s|^3 + |y|s^2/2)) = {mp.nstr(worst, 6)} (<= 1)")
    mp.mp.dps = 40


def part_g():
    print("\nPart G (evidence only: |e_k(z)| e^(-r^2/2) <= e^(-gamma(u) u^2), u = sqrt(k) - r)")
    worst = -mp.inf
    for k in list(range(0, 60)) + [100, 400, 1000, 10 ** 4, 10 ** 6]:
        for j in range(0, 401):
            r = M(j) / 400 * (2 * mp.sqrt(k) + 8)
            u = mp.sqrt(k) - r
            gam = 1 if u >= 0 else M(1) / 2
            lhs = k * mp.log(r) - mp.loggamma(k + 1) / 2 - r * r / 2 if r > 0 else (0 if k == 0 else -mp.inf)
            worst = max(worst, lhs + gam * u * u)
    print(f"  max of log(|e_k| e^(-r^2/2)) + gamma(u) u^2 over the grid: {mp.nstr(worst, 6)} (<= 0)")


if __name__ == '__main__':
    part_a()
    C1, Cchi = part_b()
    part_c(C1, Cchi)
    part_d()
    part_e()
    part_f()
    part_g()
