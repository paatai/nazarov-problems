# Curated by Paata Ivanisvili
"""Rigorous check (exact rationals / arb balls) of the printed numbers for n = 4 in Sections 4-6 of main.tex.
usage:  python3 n4_numbers.py
 - table of K(L,H) (l. 361-366), update of the radii, ratio < .638 (l. 367)
 - V bound chain: b = K sqrt(V)/2 with V <= 10^-6
 - k-range [.22,.57] (l. 533), l(.34746) > .84, 1.02 H_0(.38) < 1.22 (l. 540)
 - n = 5 numbers of l. 368-389 (e_0, b_0, L, H, 23+.07 lambda, T = 6.9, ratio .947)
"""
from flint import fmpq, arb, ctx
from math import comb
ctx.prec = 200
Q = lambda s: fmpq(*(lambda a: (int(a[0] + a[1]), 10**len(a[1])))((s.split('.') + [''])[:2])) if '/' not in s else fmpq(*map(int, s.split('/')))

def D(m, v):                       # D_m(v) = 1/(v+...+v^m)
    return 1 / sum((v**i for i in range(1, m + 1)), fmpq(0))
def K(n, L, H):
    m = n - 1
    return m * m * H**(2 * n) * (1 + m * H / L) * D(m, L)
def P(m, v):                       # int_1^v (1-u^m)_+ u^-2 du for v<=1
    return -((1 / v - 1) - (1 - v**(m - 1)) / (m - 1))

def contraction_ratio(n, L, H, T2, delta2, r2, r6):
    m = n - 1
    A0 = D(m, H); J = -P(m, L) / (1 - L**m); ell = (D(m, L) - A0) / J
    G = r6 + (r2 - r6) * delta2
    return (G + H**2 * J * T2 / (4 * ell)) / A0

print("n = 4 local part")
ok = True
pairs = [('.84', '1.22', '110.659'), ('.947', '1.118', '37.047'), ('.981', '1.039', '17.684'), ('.991', '1.019', '14.506')]
for i, (l, h, kk) in enumerate(pairs):
    L, H, KK = Q(l), Q(h), Q(kk)
    k = K(4, L, H)
    b = KK / 2000                       # sqrt(U)/2 <= K sqrt(V)/2, sqrt V <= 10^-3
    lo, hi = 1 / (1 + b), (1 + b) / (1 - b)
    print(f"  K({l},{h}) = {float(k):.5f} < {kk}: {k < KK};  updated radii [{float(lo):.6f},{float(hi):.6f}]")
    ok &= k < KK
    if i + 1 < len(pairs):
        t = lo > Q(pairs[i + 1][0]) and hi < Q(pairs[i + 1][1])
        print("     inside the next pair:", t); ok &= bool(t)
L, H = Q('.991'), Q('1.019')
rat = contraction_ratio(4, L, H, Q('14.506')**2, fmpq(9, 4) / 10**6, fmpq(1, 3), fmpq(1, 7))
print("  contraction ratio =", float(rat), "< .638:", rat < Q('.638')); ok &= rat < Q('.638')

# profile quantities, exact rational functions of k
def Y0(n, k): return (1 - (1 - k)**n) / (n * k)
def I2(n, k):
    m = n - 1
    return sum((fmpq(comb(m, i) * (-1)**i) * k**i / (i + 3) for i in range(m + 1)), fmpq(0))
def J2(n, k):
    b = (n * Y0(n, k) - 1) / (n - 1)
    return b**3 / 3 + (1 - b) * (b**2 / n + 2 * b * (1 - b) / (n * (n + 1)) + 2 * (1 - b)**2 / (n * (n + 1) * (n + 2)))
def l2(n, k): return Y0(n, k) / ((n + 2) * I2(n, k))
def H02(n, k): return Y0(n, k) / ((n + 2) * J2(n, k))
print("k-range and radii, n = 4 and 5")
for n, k0, k1 in ((4, '.22', '.57'), (5, '.20', '.53')):
    a, b = H02(n, Q(k0)), l2(n, Q(k1))
    print(f"  n={n}: H_0({k0})^2 = {float(a):.6f} < 1: {a < 1};  l({k1})^2 = {float(b):.6f} > 1: {b > 1}"); ok &= a < 1 and b > 1
a = l2(4, Q('.34746')); print(f"  l(.34746) = {float(a)**.5:.6f} > .84: {a > Q('.84')**2}"); ok &= a > Q('.84')**2
a = Q('1.02')**2 * H02(4, Q('.38')); print(f"  1.02 H_0(.38) = {float(a)**.5:.6f} < 1.22: {a < Q('1.22')**2}"); ok &= a < Q('1.22')**2
kap = lambda j: arb.pi()**(arb(j) / 2) / (arb(j) / 2 + 1).gamma()
for n, ks in ((4, ('.34746', '.38')), (5, ('.20', '.53'))):
    for k in ks: print(f"  n={n}: C({k}) =", (kap(n) / (2 * kap(n - 1)) / arb(Y0(n, Q(k)))).str(12))

print("n = 5 local part (l. 368-389)")
def M(i):
    r = fmpq(1)
    for j in range(i): r *= fmpq(4 + 2 * j, 5 + 2 * j)
    return r
V5 = fmpq(1, 25000)
e2 = V5 * (M(500) / M(250)**2 - 1); t = e2 < Q('.0173')**2; ok &= t
print("  e_0 =", float(e2)**.5, "< .0173:", t)
b0 = Q('.978'); t = (1 - Q('.0173'))**2 * fmpq(499, 503) > b0**2; ok &= t
print("  (1-e_0) sqrt(499/503) =", float((1 - Q('.0173'))**2 * fmpq(499, 503))**.5, "> .978:", t)
Lh = Q('.954'); y = fmpq(501, 505)
# 1/G(y) > 1+e0  <=>  G(y) (1+e0) < 1, G = L sqrt y + sqrt((b0^-2 - L^2)(1-y))
G = arb(Lh) * arb(y).sqrt() + (arb(b0**-2 - Lh**2) * arb(1 - y)).sqrt()
t = bool(G * arb(Q('1.0173')) < 1); ok &= t; print("  1/G(501/505) =", (1 / G).str(8), "> 1.0173:", t, " join point (b0 L)^2 < y:", (b0 * Lh)**2 < y)
t = 1 / (b0 * Lh) < Q('1.073'); ok &= t; print("  1/(b0 L) =", float(1 / (b0 * Lh)), "< 1.073:", t)
# G decreasing in y at y>= join, so the pointwise bound is monotone; r_j for n = 5
r = {0: fmpq(1)}
for j in range(0, 400, 2): r[j + 2] = -fmpq(j + 1, j + 4) * r[j]
lam = lambda j: j * (j + 3)
t = all((lam(j) * r[j])**2 <= 23 + Q('.07') * lam(j) for j in range(2, 82, 2)); ok &= t
print("  t_j^2 <= 23+.07 lambda_j, j<=80:", t, " lambda_80 r_80^2 =", float(lam(80) * r[80]**2), "<.07:", lam(80) * r[80]**2 < Q('.07')); ok &= lam(80) * r[80]**2 < Q('.07')
K5 = K(5, Lh, Q('1.073')); T = Q('6.9'); t = T**2 > 23 + Q('.07') * K5 * T; ok &= t; print("  K(.954,1.073) =", float(K5), " T^2 > 23 + .07 K T:", t)
rat = contraction_ratio(5, Lh, Q('1.073'), T**2, fmpq(18, 7) / 25000, -r[2], -r[6]); t = rat < Q('.947'); ok &= t
print("  contraction ratio =", float(rat), "< .947:", t)
print("ALL PRINTED NUMBERS CONFIRMED:", ok)
