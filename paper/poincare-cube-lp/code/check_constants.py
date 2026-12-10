"""Hostile audit B: interval-arithmetic recomputation of the explicit constants of constructor_B.md.
mpmath.iv (outward-rounded interval arithmetic). delta-ranges are treated as intervals and, where needed, subdivided.
Each line prints the enclosure and PASS/FAIL for the claimed inequality."""
from mpmath import iv, mp
iv.dps = 40
mp.dps = 40

def chk(name, enc, op, bound):
    b = iv.mpf(bound)
    if op == '<=':
        ok = enc.b <= b.a
    elif op == '<':
        ok = enc.b < b.a
    elif op == '>=':
        ok = enc.a >= b.b
    elif op == '>':
        ok = enc.a > b.b
    print(f"{'PASS' if ok else 'FAIL'}  {name}: [{mp.nstr(enc.a, 12)}, {mp.nstr(enc.b, 12)}] {op} {bound}")
    return ok

def sub(lo, hi, n):
    lo, hi = iv.mpf(lo), iv.mpf(hi)
    w = (hi - lo) / n
    return [iv.mpf([(lo + k * w).a, (lo + (k + 1) * w).b]) for k in range(n)]

pi = iv.pi
sqrt2pi = iv.sqrt(2 * pi)
phi = lambda x: iv.exp(-x * x / 2) / sqrt2pi
Phi1 = (1 + iv.mpf(mp.erf(1 / mp.sqrt(2)))) / 2  # erf evaluated at 40 digits; enclose with tiny pad
Phi1 = iv.mpf([Phi1.a - mp.mpf(10) ** -35, Phi1.b + mp.mpf(10) ** -35])

print("=== Lemma 2.6 (main term) ===")
k2 = 2 * Phi1 - 1 - 2 * phi(iv.mpf(1))
k0 = 2 * k2
chk("kappa_2 = 2Phi(1)-1-2phi(1) ~ 0.198748", k2, '>=', '0.198748')
# direct quadrature cross-check of kappa_0 = E[(1-Z^2)^2; |Z|<=1]
k0q = mp.quad(lambda z: (1 - z * z) ** 2 * mp.exp(-z * z / 2) / mp.sqrt(2 * mp.pi), [-1, 1])
print("   kappa_0 enclosure", k0, " quadrature", mp.nstr(k0q, 20))
# case 1 of the proof: c = p kappa_0 / 2^{5+delta/2}, worst at p = 1.9
c19 = iv.mpf('1.9') * k0 / iv.mpf(2) ** (5 + iv.mpf('0.05'))
chk("Lemma 2.6 case-1 constant at p=1.9 (claimed >= 0.0228)", c19, '>=', '0.0228')
for dl in sub(0, '0.1', 50):
    pass
# threshold p at which p*kappa_0/2^{5+delta/2} = 0.0228
f = lambda p: p * mp.mpf(k0.mid) / mp.mpf(2) ** (5 + (2 - p) / 2) - mp.mpf('0.0228')
pt = mp.findroot(f, 1.9)
print("   case-1 constant equals 0.0228 at p =", mp.nstr(pt, 10))
cnear = iv.mpf(2 - iv.mpf('1e-6')) * k0 / iv.mpf(2) ** (5 + iv.mpf('5e-7'))
chk("Lemma 2.6 case-1 constant for delta<=1e-6", cnear, '>=', '0.0248')
# proposed fix: split at |a|=1: |a|<1 => B2 >= p delta kappa0 2^{-4-delta}; |a|>=1 => B1 >= 1-p/2 = delta/2
for dl in sub(0, '0.1', 20):
    p = 2 - dl
    chk(f"  fix: p kappa0 / 2^(4+delta), delta in [{mp.nstr(dl.a,3)},{mp.nstr(dl.b,3)}]", p * k0 / iv.mpf(2) ** (4 + dl), '>=', '0.044') if dl.a == 0 or dl.b > mp.mpf('0.0999') else None
p = 2 - iv.mpf('0.1')
chk("  fix at delta=0.1: p kappa0/2^(4+delta)", p * k0 / iv.mpf(2) ** (4 + iv.mpf('0.1')), '>=', '0.044')
# case 2 of the proof
chk("Lemma 2.6 case 2: (p/4) 2^{delta/2} <= 0.5*2^0.05", iv.mpf('0.5') * iv.mpf(2) ** iv.mpf('0.05'), '<', '0.518')

print("=== Lemma 2.4 ===")
chk("log2/log(16 sqrt(pi/2))", iv.log(2) / iv.log(16 * iv.sqrt(pi / 2)), '>=', '0.2311')
chk("8 sqrt(pi/2)", 8 * iv.sqrt(pi / 2), '<=', '10.027')

print("=== Lemma 2.5 (large perturbations), delta in [0,0.1] ===")
okall = True
for dl in sub(0, '0.1', 200):
    p = 2 - dl
    Cp = (8 * iv.sqrt(pi / 2)) ** dl / 2
    kap = Cp ** (1 / p)
    fac = iv.mpf(2) ** (dl / p)
    x = iv.sqrt(iv.mpf(111))  # x >= sqrt(1+eps) >= sqrt(111); ratio decreasing in x
    r = fac * (1 + kap * (1 + x)) / x
    okall &= (r.b < 1)
    x = iv.mpf(20)
    r2 = (fac * (1 + kap * (1 + x)) / x) ** p
    okall &= (r2.b <= mp.mpf('0.85'))
print(("PASS" if okall else "FAIL") + "  Lemma 2.5: Ent^(1/p)/x < 1 at 1+eps=111 and (.)^p <= 0.85 at 1+eps=400, all delta in [0,0.1]")
Cp = (8 * iv.sqrt(pi / 2)) ** iv.mpf('0.1') / 2
chk("C_perp at delta=0.1", Cp, '<=', '0.6297')
chk("sqrt(C_perp(0.1))", iv.sqrt(Cp), '<=', '0.7935')
chk("2^(0.1/1.9)", iv.mpf(2) ** (iv.mpf('0.1') / iv.mpf('1.9')), '<=', '1.0372')
x = iv.mpf(20)
chk("1.0372*(1.7935/20+0.7935)  [as written; claimed <= 0.916]", iv.mpf('1.0372') * (iv.mpf('1.7935') / x + iv.mpf('0.7935')), '<=', '0.916')
chk("exact factor at delta=0.1, x=20", iv.mpf(2) ** (iv.mpf('0.1') / iv.mpf('1.9')) * (1 + iv.sqrt(Cp) * 21) / 20, '<=', '0.916')
chk("0.916^1.9", iv.mpf('0.916') ** iv.mpf('1.9'), '<=', '0.85')
chk("c_p at p=1.9 (2.3)", iv.mpf('1.9') * iv.mpf('0.9') * iv.mpf(2) ** iv.mpf('-1.1'), '>=', '0.797')

print("=== Lemma 2.7 (linear term) ===")
chk("1+15^(1/3)", 1 + iv.mpf(15) ** (iv.mpf(1) / 3), '<=', '3.467')
chk("13*(1+15^(1/3))", 13 * (1 + iv.mpf(15) ** (iv.mpf(1) / 3)), '<=', '45.1')
chk("1/(e(1-delta)) at delta=1/2", 1 / (iv.e * iv.mpf('0.5')), '<', '1')
chk("discriminant 4.1^2-4*4.21 < 0", iv.mpf('4.1') ** 2 - 4 * iv.mpf('4.21'), '<', '0')

print("=== Lemma 4.1, delta in [0,1e-6] (subdivided) ===")
L = 6000  # log Lambda
names = {}
def upd(k, v):
    names[k] = v if k not in names else iv.mpf([min(names[k].a, v.a), max(names[k].b, v.b)])
for dl in sub(0, '1e-6', 20):
    p = 2 - dl
    upd('c_p', p * (p - 1) * iv.mpf(2) ** (p - 3))
    upd('(1+Lam)^delta <= 2^d e^{6000 d}', iv.mpf(2) ** dl * iv.exp(L * dl))
    upd('2/(p(p-1))', 2 / (p * (p - 1)))
    upd('Ev1^2 factor', 2 / (p * (p - 1)) * iv.mpf(2) ** dl * iv.exp(L * dl))
    upd('1/c_p', 1 / (p * (p - 1) * iv.mpf(2) ** (p - 3)))
    upd('log Lambda^{1-p} = -6000(1-d)', -L * (1 - dl))
    upd('0.5 + 4.1*2d/(1-d)', iv.mpf('0.5') + iv.mpf('4.1') * 2 * dl / (1 - dl))
    upd('(2p/R)^p, R=100', (2 * p / 100) ** p)
    upd('2^d 5^p 2^{p-1}', iv.mpf(2) ** dl * iv.mpf(5) ** p * iv.mpf(2) ** (p - 1))
    upd('(1+1/eta)(1+2d/(1-d) phi(0))', 5 * (1 + 2 * dl / (1 - dl) * phi(iv.mpf(0))))
    # tau coefficient: (sqrt(2pi) e^{5000} + 102.51) * Lambda^{1-p} * (1/c_p); report log
    tc = iv.log(sqrt2pi * iv.exp(iv.mpf(5000)) + iv.mpf('102.51')) - L * (1 - dl) + iv.log(1 / (p * (p - 1) * iv.mpf(2) ** (p - 3)))
    upd('log tau-coefficient (claimed <= -999)', tc)
for k, v in names.items():
    print(f"   {k}: [{mp.nstr(v.a, 12)}, {mp.nstr(v.b, 12)}]")
chk("c_p >= 0.99999", names['c_p'], '>=', '0.99999')
chk("(1+Lam)^delta <= 1.00602", names['(1+Lam)^delta <= 2^d e^{6000 d}'], '<=', '1.00602')
chk("2/(p(p-1)) <= 1.000002", names['2/(p(p-1))'], '<=', '1.000002')
chk("E v1^2 <= 1.0061 eps1", names['Ev1^2 factor'], '<=', '1.0061')
chk("1/c_p <= 1.00001", names['1/c_p'], '<=', '1.00001')
chk("log Lambda^{1-p} <= -5999.99", names['log Lambda^{1-p} = -6000(1-d)'], '<=', '-5999.99')
chk("pi phi(0) + 2 sqrt 2 <= 4.1", pi * phi(iv.mpf(0)) + 2 * iv.sqrt(2), '<=', '4.1')
chk("E[W A^2] factor <= 0.50001", names['0.5 + 4.1*2d/(1-d)'], '<=', '0.50001')
chk("2 sqrt(pi/2) <= 2.51", 2 * iv.sqrt(pi / 2), '<=', '2.51')
chk("log tau-coeff <= -999", names['log tau-coefficient (claimed <= -999)'], '<=', '-999')
chk("(2p/R)^p <= 0.0016001", names['(2p/R)^p, R=100'], '<=', '0.0016001')
chk("2^d 5^p 2^{p-1} <= 50.0001", names['2^d 5^p 2^{p-1}'], '<=', '50.0001')
chk("5(1+2d/(1-d)phi(0)) <= 5.0001", names['(1+1/eta)(1+2d/(1-d) phi(0))'], '<=', '5.0001')
chk("1.5625*0.50001*1.0061 <= 0.787", iv.mpf('1.5625') * iv.mpf('0.50001') * iv.mpf('1.0061'), '<=', '0.787')
chk("50.0001*0.0016001*1.00001 <= 0.0801", iv.mpf('50.0001') * iv.mpf('0.0016001') * iv.mpf('1.00001'), '<=', '0.0801')
# tau^2 and tau^p terms, tau <= e^{-999} eps2, eps2 <= 399: (5.0001 tau^2 + 100.0002 tau^p)/eps2
lt = iv.mpf(-999)
t2 = iv.log(iv.mpf('5.0001')) + 2 * lt + iv.log(iv.mpf(399))
tp = iv.log(iv.mpf('100.0002')) + (2 - iv.mpf('1e-6')) * lt + (1 - iv.mpf('1e-6')) * iv.log(iv.mpf(399))
chk("log10 of tau^2-term coefficient", t2 / iv.log(10), '<=', '-800')
chk("log10 of tau^p-term coefficient", tp / iv.log(10), '<=', '-800')
# 0.787 eps1 + (0.0801 + 1e-800) eps2 <= 0.79 (eps1 + eps2): need both coefficients <= 0.79
chk("max(0.787, 0.0801+1e-800) <= 0.79", iv.mpf('0.0801') + iv.mpf(10) ** -800, '<=', '0.787')

print("=== Theorem 2E arithmetic, delta in [0,1e-6] ===")
C2max = iv.mpf(0)
for dl in sub(0, '1e-6', 20):
    p = 2 - dl
    Cp = (8 * iv.sqrt(pi / 2)) ** dl / 2
    cp = p * (p - 1) * iv.mpf(2) ** (p - 3)
    C1 = cp ** (-iv.mpf(1) / 2) + cp ** (-1 / p) * iv.mpf(399) ** (1 / p - iv.mpf(1) / 2)
    C2 = p * iv.mpf('45.1') * Cp ** (1 / p) * C1
    C2max = iv.mpf([0, max(C2max.b, C2.b)])
    upd('Cperp^(1/p)', Cp ** (1 / p)); upd('C1(399)', C1)
print("   Cperp^(1/p):", names['Cperp^(1/p)'], " C1(399):", names['C1(399)'])
chk("C_perp^(1/p) <= 0.70712", names['Cperp^(1/p)'], '<=', '0.70712')
chk("C1(399) <= 2.0001", names['C1(399)'], '<=', '2.0001')
chk("C2 <= 127.6", C2max, '<=', '127.6')
chk("127.6^2/0.84 <= 19400", iv.mpf('127.6') ** 2 / iv.mpf('0.84'), '<=', '19400')
chk("0.0228 - 19400e-6 >= 0.0034 - 1e-30 (equality at delta=1e-6)", iv.mpf('0.0228') - 19400 * iv.mpf('1e-6'), '>=', '0.003399999999999999999999999999')
chk("0.0228 - C2^2/0.84*1e-6 (exact C2 bound)", iv.mpf('0.0228') - C2max ** 2 / iv.mpf('0.84') * iv.mpf('1e-6'), '>=', '0.0034')
# largest delta allowed by the final inequality with the proved constants (C2 at delta=1e-6, c_A=0.0248 near 2)
print("   delta-threshold c_A*0.84/C2^2 with c_A=0.0228:", mp.nstr(mp.mpf('0.0228') * mp.mpf('0.84') / mp.mpf(C2max.b) ** 2, 8))

print("=== Theorem 2 (non-explicit): Lemma 2.4 factor vs 1 - c_A delta/8 ===")
for d in ['1e-1', '1e-2', '1e-3']:
    dl = iv.mpf(d)
    print("   delta", d, " (1/2)20.053^delta =", mp.nstr(((16 * iv.sqrt(pi / 2)) ** dl / 2).b, 8), " 1-0.00285delta =", mp.nstr((1 - iv.mpf('0.00285') * dl).a, 8))
