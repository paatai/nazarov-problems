"""Hostile audit B (evidence only): 40-digit spot checks.
(1) Section 5.1: ratio of (HL) for u(x)=x, i.e. 2*int_0^inf D_m(m+x) phi(x) dx, at the reported (p, m).
(2) (E1)-(E3) at adversarial points (t near -1, -2, -2/3, large |t|, tiny |t|) for q in a grid incl. q -> 1, 2.
(3) Lemma 2.7: |theta|/(delta(1+z^2)) at near-singular points (a+z ~ 0, |a| ~ 2, large z), compared with 13.
"""
import mpmath as mp
mp.mp.dps = 40
phi = lambda x: mp.exp(-x * x / 2) / mp.sqrt(2 * mp.pi)

def D(m, y, p):
    return abs(y) ** p - abs(m) ** p - p * abs(m) ** (p - 2) * m * (y - m)

print("(1) Section 5.1 (HL) ratios for u(x)=x:")
for p, m, rep in [('1.99', '-0.25', 1.000855), ('1.9', '-0.25', 1.009958), ('1.7', '-0.2', 1.042431), ('1.5', '-0.15', 1.097415)]:
    p, m = mp.mpf(p), mp.mpf(m)
    val = mp.quad(lambda x: D(m, m + x, p) * phi(x), [0, -m, mp.inf])
    print(f"   p={mp.nstr(p,4)} m={mp.nstr(m,3)}: ratio = {mp.nstr(2 * val, 10)} (reported {rep})")

print("(2) (E1)-(E3) minimum normalized slack at adversarial points (150 digits; |t| down to 1e-30):")
mp.mp.dps = 150
worst = {'E1': mp.inf, 'E2': mp.inf, 'E3': mp.inf}
ts = []
for c in ['-1', '-2', '-0.6666666666666667', '-4.85', '0.5', '3']:
    for e in range(-30, 0, 3):
        for s in [-1, 1]:
            ts.append(mp.mpf(c) + s * mp.mpf(10) ** e)
ts += [mp.mpf(10) ** e * s for e in range(-25, 9) for s in [-1, 1]]
for qs in ['1.000001', '1.01', '1.1', '1.3', '1.5', '1.7', '1.769', '1.9', '1.99', '1.999999', '2']:
    q = mp.mpf(qs)
    for t in ts:
        if t == 0:
            continue
        L = abs(1 + t) ** q
        e1 = (1 + q * t + 2 ** (2 - q) * abs(t) ** q - L) / abs(t) ** q
        e2 = (1 + q * t + t * t - L) / (t * t)
        Q = L - 1 - q * t
        e3 = (Q - q * (q - 1) / 2 * t * t * (1 + abs(t)) ** (q - 2)) / (t * t * (1 + abs(t)) ** (q - 2))
        worst['E1'] = min(worst['E1'], e1); worst['E2'] = min(worst['E2'], e2); worst['E3'] = min(worst['E3'], e3)
print("   ", {k: mp.nstr(v, 5) for k, v in worst.items()}, "(>= 0 expected; equality cases t->0 for E2,E3 at q=2)")

print("(3) Lemma 2.7: max |theta|/(delta(1+z^2)) at near-singular points")
mp.mp.dps = 40
mx = mp.mpf(0)
for ds in ['0.5', '0.1', '1e-3', '1e-6']:
    d = mp.mpf(ds)
    F = lambda y: abs(y) ** (-d) * y if y != 0 else mp.mpf(0)
    for a in ['0', '0.3', '1', '1.999', '2', '2.001', '3', '10', '1e3', '-2.001', '-7']:
        a = mp.mpf(a)
        for z in [-a + mp.mpf(10) ** e * s for e in range(-12, 1, 2) for s in [-1, 1]] + [mp.mpf(x) for x in ['-50', '-5', '-1.2', '0.7', '1.2', '5', '50', '1e4']]:
            if abs(a) <= 2:
                th = F(a + z) - a - z
            else:
                th = F(a + z) - F(a) - (1 - d) * abs(a) ** (-d) * z
            mx = max(mx, abs(th) / (d * (1 + z * z)))
print("    max ratio =", mp.nstr(mx, 6), "(claimed <= 13; constructor's grid: <= 1.84)")

print("(4) pointwise constant K_q = sup_t (|1+t|^q-1-qt)/|t|^q (first-order loss of the pointwise route):")
for qs in ['1.9', '1.99', '1.999']:
    q = mp.mpf(qs)
    f = lambda t: (abs(1 + t) ** q - 1 - q * t) / abs(t) ** q
    best = max((f(mp.mpf(t) / 100), mp.mpf(t) / 100) for t in list(range(-2000, -1)) + list(range(1, 2000)))
    t0 = mp.findroot(lambda t: mp.diff(f, t), best[1])
    print(f"    q={qs}: K_q = {mp.nstr(f(t0), 8)} at t = {mp.nstr(t0, 6)}; (K_q-1)/delta = {mp.nstr((f(t0) - 1) / (2 - q), 5)}")
print("    0.9161^1.9 =", mp.nstr(mp.mpf('0.9161') ** mp.mpf('1.9'), 8), "(fix F2: <= 0.85)")
