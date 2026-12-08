"""Hostile audit B (N064): independent recomputation of the constants and conditions of constructor_B.md.

Written from the text of constructor_B.md (not from code_B). High precision (mpmath) where exponents are large.
Run: nice -n 10 python3 recompute.py > recompute.txt
"""
import mpmath as mp

mp.mp.dps = 40
pi = mp.pi


def params(L):
    L = mp.mpf(L)
    l = mp.log(L)
    g = 2 * mp.sqrt(l)
    b = g / (2 * pi)
    rin = L ** mp.mpf(0.25)
    rout = mp.sqrt(g * L / pi)
    v = (g * L) ** mp.mpf(-0.5)
    sc = 2 * g
    eta = L ** -2
    a = 3 * mp.sqrt(l)
    th_in, th_out = rin / b, rout / b
    kbar = (1 + th_in ** -2) / rin
    kpbar = b * (1 + 4 * th_in ** -2) / rin ** 3
    eps2 = kbar ** 2 * sc ** 2 / 3 + kbar / 2
    eps1 = v * g / (4 * pi) * mp.log(rout / rin)
    g1 = g * (1 - g ** 2 / (32 * rin ** 2))
    Phibar = 170 * g ** 2 * mp.e ** (mp.mpf('0.36') * (g - 1) - (g - 1) ** 2 / 2)
    S2bar = 2 * (L + 2 * a + 3) * (3 * L + 2 * a + 2) * (a + 1) ** 2 * mp.e ** (mp.mpf('0.36') * (a - 1.5) - (a - 1.5) ** 2)
    epsh = 60 * eta * (rout + 4.5) + S2bar
    f0 = lambda s: mp.e ** (v * s - s * s / 2)
    T0 = 2 * mp.quad(f0, [sc, sc + 5, mp.inf])
    T1 = 2 * mp.quad(lambda s: s * f0(s), [sc, sc + 5, mp.inf])
    Fp = lambda u: b / 2 * (u * mp.sqrt(1 + u * u) + mp.asinh(u))
    Larm = Fp(th_out) - Fp(th_in)
    return dict(L=L, l=l, g=g, b=b, rin=rin, rout=rout, v=v, sc=sc, eta=eta, a=a, th_in=th_in, th_out=th_out, kbar=kbar,
                kpbar=kpbar, eps2=eps2, eps1=eps1, g1=g1, Phibar=Phibar, S2bar=S2bar, epsh=epsh, T0=T0, T1=T1, Larm=Larm)


def conditions(P):
    g, rin, rout, v, a = P['g'], P['rin'], P['rout'], P['v'], P['a']
    return {
        'A1 g>=10': (g, g >= 10),
        'A2 kbar<=0.002': (P['kbar'], P['kbar'] <= 0.002),
        'A3 eps2<=0.01': (P['eps2'], P['eps2'] <= 0.01),
        'A4 v<=0.01': (v, v <= 0.01),
        'A5a g/rin<=0.3': (g / rin, g <= 0.3 * rin),
        'A5b g^3/(16 rin^2)<=1': (g ** 3 / (16 * rin ** 2), g ** 3 <= 16 * rin ** 2),
        'A6 th_in>=10': (P['th_in'], P['th_in'] >= 10),
        'A7 eps1<=0.01': (P['eps1'], P['eps1'] <= 0.01),
        'A8 1.28kpbar/(v/40)<=1': (1.28 * P['kpbar'] / (v / 40), 1.28 * P['kpbar'] <= v / 40),
        'A9 log Phibar - log(v/20)<=0': (mp.log(P['Phibar']) - mp.log(v / 20), P['Phibar'] <= v / 20),
        'A10 log epsh - log(v/20)<=0': (mp.log(P['epsh']) - mp.log(v / 20), P['epsh'] <= v / 20),
        'A11 log(T0+T1)<=log 1e-40': (mp.log(P['T0'] + P['T1']), P['T0'] + P['T1'] <= mp.mpf('1e-40')),
        'A12 (a+1.5)/rout<=1e-4': ((a + 1.5) / rout, (a + 1.5) / rout <= mp.mpf('1e-4')),
        'A13 ((rout+a)^2+1)/rout^2<=1.001': (((rout + a) ** 2 + 1) / rout ** 2, (rout + a) ** 2 + 1 <= mp.mpf('1.001') * rout ** 2),
    }


print("=== (A1)-(A13) at L0 = 1e12 (text definitions) ===")
P0 = params(mp.mpf(10) ** 12)
for k in ['g', 'rin', 'rout', 'v', 'a', 'th_in', 'kbar', 'kpbar', 'eps2', 'eps1', 'g1', 'Larm']:
    print(f"  {k:6s} = {mp.nstr(P0[k], 10)}")
print(f"  log Phibar = {mp.nstr(mp.log(P0['Phibar']), 8)}, log(v/20) = {mp.nstr(mp.log(P0['v'] / 20), 8)}")
print(f"  log(60 eta (rout+4.5)) = {mp.nstr(mp.log(60 * P0['eta'] * (P0['rout'] + 4.5)), 8)}, log S2bar = {mp.nstr(mp.log(P0['S2bar']), 8)}")
for k, (val, ok) in conditions(P0).items():
    print(f"  {k:36s} value {mp.nstr(val, 6):>14s}  {'OK' if ok else 'FAIL'}")
print(f"  L - pi sqrt(L)/g = {mp.nstr(P0['L'] - pi * mp.sqrt(P0['L']) / P0['g'], 15)} <= Larm = {mp.nstr(P0['Larm'], 15)} <= L")

print("\n=== grid check: L = 10^12 ... 10^14 (step 10^0.002), then 10^14 ... 10^300 (step 10^0.05) ===")
worst = {}
exps = [12 + 0.002 * i for i in range(1001)] + [14 + 0.05 * i for i in range(1, 5721)]
allok = True
for e in exps:
    P = params(mp.mpf(10) ** e)
    for k, (val, ok) in conditions(P).items():
        if not ok:
            allok = False
            print("  FAIL", k, e)
print(f"  all conditions hold on the grid: {allok}")

print("\n=== monotonicity of each condition's margin near L0 (values at L0, 10^12.5, 10^13, 10^20, 10^100) ===")
for e in [12, 12.5, 13, 20, 100]:
    P = params(mp.mpf(10) ** e)
    c = conditions(P)
    print(f"  L=1e{e}: " + ", ".join(f"{k.split()[0]}={mp.nstr(v_[0], 4)}" for k, v_ in c.items()))

print("\n=== one-dimensional constants ===")
w = lambda s: mp.e ** (mp.mpf('0.01') * abs(s) - mp.mpf('0.495') * s * s)
I = lambda f: 2 * mp.quad(lambda s: w(s) * f(s), [0, 5, mp.inf])
C1 = I(lambda s: s ** 2 / 4 + s ** 3 / 6)
C2 = I(lambda s: s ** 2 / 4 + mp.mpf('0.51') * s ** 3)
C3 = I(lambda s: s ** 2 / 2 + s ** 3 / 4 + s ** 4 / 6)
print(f"  C1' = {mp.nstr(C1, 8)} (used 1.4); C2' = {mp.nstr(C2, 8)} (used 2.8); C3' = {mp.nstr(C3, 8)} (used 3.7)")
print(f"  int e^(0.01|s|-0.495 s^2)|s| ds = {mp.nstr(I(lambda s: s), 8)}  (Remark 6.1 uses |d_y J| <= 2.1)")
print(f"  sqrt(2 pi) e^(-1/8) = {mp.nstr(mp.sqrt(2 * pi) * mp.e ** (-mp.mpf(1) / 8), 8)}; sqrt(2pi/0.99) = {mp.nstr(mp.sqrt(2 * pi / 0.99), 8)}")
ct = -mp.nsum(lambda k: mp.log(1 - mp.e ** (-(1 + mp.log(k)) ** 2)), [2, mp.inf])
print(f"  c_t = {mp.nstr(ct, 8)} (bound 0.26); 1.06 e^-1 (pi^2/6-1) = {mp.nstr(1.06 * mp.e ** -1 * (pi ** 2 / 6 - 1), 8)}")
G = lambda x: (1 + x) ** 2 * mp.e ** (mp.mpf('0.36') * x - x * x / 2)
xm = mp.findroot(lambda x: 2 / (1 + x) + mp.mpf('0.36') - x, 1.2)
sG = mp.nsum(lambda m: G(m), [1, mp.inf])
sG1 = mp.nsum(lambda m: (m + 1) * G(m), [1, mp.inf])
print(f"  argmax G = {mp.nstr(xm, 8)}, max G = {mp.nstr(G(xm), 8)}, G(1) = {mp.nstr(G(1), 8)}, sum G(m) = {mp.nstr(sG, 8)}, sum (m+1)G(m) = {mp.nstr(sG1, 8)}")
crude_a = 4 * G(xm) + 2 * (G(xm) + sG - G(1))
crude_b = 8 * G(xm) + 2 * (3 * G(xm) + sG1 - 2 * G(1) + sG - G(1))
print(f"  crude lattice bounds: sum F~ <= {mp.nstr(crude_a, 6)} (text: <=28), sum |w| F~ <= {mp.nstr(crude_b, 6)} (text: <=77)")
print(f"  int_0^inf (1+w)^2 e^(-8w) dw = {mp.nstr(mp.mpf(1)/8 + mp.mpf(2)/64 + mp.mpf(2)/512, 8)} (text: <= 0.161)")
print(f"  e^(0.01+0.17725+0.125) = {mp.nstr(mp.e ** (0.01 + 0.17725 + 0.125), 8)} (text: <= 1.367); 1.367*2.01 = {1.367 * 2.01}")
print(f"  (2/pi) sqrt(0.85) (2/1.005) = {mp.nstr(2 / pi * mp.sqrt(0.85) * 2 / 1.005, 8)} (G3: >= 1.16)")
print(f"  e^0.188 = {mp.nstr(mp.e ** 0.188, 8)} (<= 1.22); 3 sqrt(pi) 1.0001 = {mp.nstr(3 * mp.sqrt(pi) * 1.0001, 8)} (<= 5.32)")

print("\n=== numerical steps of Prop. A / Thm RS' at the WORST values allowed by (A1)-(A13) ===")
kb, vmax = mp.mpf('0.002'), mp.mpf('0.01')
Phib = vmax / 20            # (A9) at its extreme, in absolute terms (Phibar <= v/20 <= 5e-4)
dJ = 1.4 * kb + mp.mpf('1e-40') + Phib
print(f"  A(1): 1.4 kbar + T0 + Phibar <= {mp.nstr(dJ, 6)} (text 0.0034); |J| >= {mp.nstr(mp.sqrt(2 * pi) * mp.e ** (-mp.mpf(1) / 8) - dJ, 6)}; "
      f"|g*b|/e^(-v s0) >= {mp.nstr(mp.e ** (-mp.mpf(1) / 8) * 2.2, 6)}")
# A(2): kpbar <= v/51.2 by (A8), Phibar <= v/20 by (A9): |d log|J|| <= (2.8 kpbar + Phibar)/2.2 in units of v
r2 = (2.8 / 51.2 + 1 / 20) / 2.2
print(f"  A(2): |d_s0 log|J|| <= {r2:.5f} v (text <= v/20 = 0.05 v)")
lo, hi = (1 - r2) / (1 + float(kb) / 2), (1 + r2) / (1 - float(kb) / 2)
print(f"  A(4): drift of model in [{lo:.5f} v, {hi:.5f} v] (text [0.949 v, 1.052 v])")
ey = (3.7 * kb + mp.sqrt(0.25 + vmax ** 2) * (1.4 * kb + Phib) + Phib + mp.mpf('2e-40')) / 2.2
print(f"  A(4): |e_y| <= {mp.nstr(ey, 6)} (text 0.0044); outward push >= {mp.nstr(1 - ey, 6)} (text 0.995); "
      f"|grad U*| <= {mp.nstr(1.052 * vmax + 1 + ey, 6)} (text 1.02)")
epsh = vmax / 20
pert = 1.02 * 1.22 * epsh / (1.94 - 1.22 * epsh)
print(f"  Thm RS' step 3: perturbation <= {mp.nstr(pert / epsh, 6)} eps_h <= {mp.nstr(pert / vmax, 6)} v (text 0.642 eps_h, 0.033 v)")
print(f"  (ii'): [{0.949 - float(pert / vmax):.4f} v, {1.052 + float(pert / vmax):.4f} v] within [0.9 v, 1.1 v]; (i'): >= {0.995 - float(pert):.5f}")

print("\n=== Remark 6.1 constants (C >= 1, s0 = C, y = 0) ===")
for C in [1, 1.5, 2, 3]:
    C = mp.mpf(C)
    Jtr_lo = mp.quad(lambda s: mp.e ** (-vmax * s - s * s / 2), [0, mp.inf])  # crude lower bound (C >= 0, v <= 0.01)
    Jtr = mp.quad(lambda s: mp.e ** (-s * s / 2), [-C, mp.inf])
    dlog_max = (mp.e ** (-C * C / 2 + 0.01 + float(vmax) * C) * 1.0 + 0.13 * vmax * 1.23) / 1.23
    gradn = 2.1 / 1.23
    print(f"  C={mp.nstr(C, 3)}: J^tr(v=0) = {mp.nstr(Jtr, 6)}, crude lower {mp.nstr(Jtr_lo, 6)}; |<grad U*,t>| <= {mp.nstr(dlog_max + vmax, 5)}; "
          f"|<grad U*,n>| <= {mp.nstr(gradn, 5)}; Euclidean |grad U*| <= {mp.nstr(mp.sqrt(gradn ** 2 + (dlog_max + vmax) ** 2), 5)} (text 1.72)")

print("\n=== Lemma 7.1 and Corollary 5.3' arithmetic ===")
print(f"  1.001*4/pi = {mp.nstr(1.001 * 4 / pi, 8)} (<= 1.28)")
R0 = mp.mpf('5e11')
worst_ratio, ok_lam = mp.mpf(0), True
for i in range(0, 4001):
    e = mp.log10(R0) + (300 - mp.log10(R0)) * i / 4000
    R = mp.mpf(10) ** e
    L = 2 * R + 2 * mp.sqrt(R)
    P = params(L) if i % 400 == 0 else None
    l = mp.log(L)
    g = 2 * mp.sqrt(l)
    # lambda - R >= (L - pi sqrt(L)/g - 4g - 1)/2 - R = (2 sqrt(R) - pi sqrt(L)/g - 4g - 1)/2, by G1(a); no cancellation
    lam_minus_R = (2 * mp.sqrt(R) - pi * mp.sqrt(L) / g - 4 * g - 1) / 2
    lam = R + lam_minus_R
    ok_lam &= lam_minus_R > 0
    B = (6 + 1 / pi) * mp.sqrt(g) * L ** 1.5 + 1.28 * g * L * l + 5.1 * L + 3 * mp.sqrt(L) + 2 * l + 2
    ratio = B / (R ** 1.5 * mp.log(R) ** 0.25)
    worst_ratio = max(worst_ratio, ratio)
    if i in (0, 1, 400, 2000, 4000):
        print(f"  R = 1e{mp.nstr(e, 5)}: lambda - R >= {mp.nstr(lam_minus_R, 6)} (= {mp.nstr(lam_minus_R / mp.sqrt(R), 4)} sqrt R), B/(R^1.5 (log R)^0.25) = {mp.nstr(ratio, 8)}")
print(f"  lambda > R on the grid: {ok_lam}; max ratio = {mp.nstr(worst_ratio, 8)} (claimed <= 25.44 <= 26); 4(6+1/pi) = {mp.nstr(4 * (6 + 1 / pi), 8)}")
lR = mp.log(R0)
LL = 2 * R0 + 2 * mp.sqrt(R0)
print(f"  at R0: log L/log R = {mp.nstr(mp.log(LL) / lR, 8)}, (.)^(1/4) = {mp.nstr((mp.log(LL) / lR) ** 0.25, 8)}; 1.026^(1/4) = {mp.nstr(mp.mpf('1.026') ** 0.25, 8)}; "
      f"(L/2R)^1.5 - 1 = {mp.nstr((LL / (2 * R0)) ** 1.5 - 1, 6)}")
C_small = 26 * R0 ** 1.5 * lR ** 0.25 / (2 ** 1.5 * mp.log(2) ** 0.25)
print(f"  small-R constant C = 26 R0^1.5 (log R0)^0.25 / (2^1.5 (log 2)^0.25) = {mp.nstr(C_small, 6)}")
