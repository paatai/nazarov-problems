"""Paper audit 1, version 2: checks of the constants of Section 8 of main.tex
and of the slip in Lemma 4.1 of blind_reconstruction_B2.md.
Evidence only (mpmath, 50 digits; grids, not interval arithmetic), except where
an inequality is reduced to a closed form that is checked exactly.
Run: python3 check_section8.py
"""
import mpmath as mp

mp.mp.dps = 50
log, sqrt, pi, e = mp.log, mp.sqrt, mp.pi, mp.e
rho = lambda x: mp.npdf(x)
Ncdf = lambda x: mp.ncdf(x)


def hdr(s):
    print("\n== " + s)


# ---------------------------------------------------------------- B2 Lemma 4.1
hdr("B2 Lemma 4.1, case |z| > a/2: the intermediate step")
# B2: |r(z)| <= delta*|z|*(8/|z| + log(3|z|) + log(2|z|))      (true)
#        <= delta*(8 + 2|z| log(3+|z|))                        (claimed; false for large |z|)
#        <= delta*Lambda_2(z), Lambda_2 = 8 + z^2/2 + 2|z| log(3+|z|)
# Middle step <=> log(6 z^2) <= 2 log(3+|z|) <=> 5z^2 - 6|z| - 9 <= 0 <=> |z| <= (3+3*sqrt(6))/5
zc = (3 + 3 * sqrt(6)) / 5
print("middle step holds iff |z| <= (3+3 sqrt 6)/5 =", mp.nstr(zc, 12))
for z in [1, 2, zc, 2.1, 3, 10, 100, 1e6]:
    z = mp.mpf(z)
    lhs = 8 + z * log(3 * z) + z * log(2 * z)
    mid = 8 + 2 * z * log(3 + z)
    lam2 = 8 + z ** 2 / 2 + 2 * z * log(3 + z)
    print(f"z={mp.nstr(z,8):>10}  B2-bound={mp.nstr(lhs,10):>14}  claimed middle={mp.nstr(mid,10):>14}"
          f"  middle ok={lhs <= mid + mp.mpf(10)**-40}  Lambda2={mp.nstr(lam2,10):>14}  final ok={lhs <= lam2}")
# Final step: 8 + |z| log(6z^2) <= Lambda_2(z) <=> h(z) := log(6z^2/(3+z)^2) - z/2 <= 0 for z >= 1.
# h'(z) = 6/(z(3+z)) - 1/2 vanishes only at z0 = (-3+sqrt(57))/2, so max_{z>=1} h = max(h(1), h(z0)).
h = lambda z: log(6 * z ** 2 / (3 + z) ** 2) - z / 2
z0 = (-3 + sqrt(57)) / 2
print("final step: max_{|z|>=1} [log(6z^2/(3+|z|)^2) - |z|/2] = max(h(1), h(z0)) =",
      mp.nstr(max(h(1), h(z0)), 10), "at z0 =", mp.nstr(z0, 10), "(< 0, so the final bound holds)")

hdr("B2 Lemma 4.1 final pointwise bound and the paper's Lemma 8.9 bound, sampled")
def F(y, d):
    return mp.sign(y) * abs(y) ** (1 - d)

def Fp(y, d):
    return (1 - d) * abs(y) ** (-d)

worst_B2 = mp.mpf(0)
worst_paper = mp.mpf(0)
worst_L2_vs_13 = mp.mpf(0)
grid_a = [mp.mpf(k) / 4 for k in range(-40, 41)] + [mp.mpf(x) for x in (2.0001, -2.0001, 50, -50, 1000)]
grid_z = [mp.mpf(k) / 8 for k in range(-400, 401)] + [mp.mpf(x) for x in (-1e4, -1e3, 1e3, 1e4)]
for d in [mp.mpf(x) for x in ("0.5", "0.2", "0.1", "0.01", "0.001")]:
    for a in grid_a:
        for z in grid_z:
            if abs(a) <= 2:
                th = F(a + z, d) - a - z
                lam = 1 + (2 + abs(z)) * log(3 + abs(z))
            else:
                th = F(a + z, d) - F(a, d) - Fp(a, d) * z
                lam = 8 + z ** 2 / 2 + 2 * abs(z) * log(3 + abs(z))
            worst_B2 = max(worst_B2, abs(th) / (d * lam))
            worst_paper = max(worst_paper, abs(th) / (13 * d * (1 + z ** 2)))
for z in grid_z:
    lam2 = 8 + z ** 2 / 2 + 2 * abs(z) * log(3 + abs(z))
    lam1 = 1 + (2 + abs(z)) * log(3 + abs(z))
    worst_L2_vs_13 = max(worst_L2_vs_13, max(lam1, lam2) / (13 * (1 + z ** 2)))
print("max |theta| / (delta * B2's Lambda_i)      =", mp.nstr(worst_B2, 8), "(<= 1 needed)")
print("max |theta| / (13 delta (1+z^2)) (paper)   =", mp.nstr(worst_paper, 8), "(<= 1 needed)")
print("max max(Lambda_1,Lambda_2)/(13(1+z^2))     =", mp.nstr(worst_L2_vs_13, 8),
      "(<= 1: B2's corrected bound implies the paper's)")

# ---------------------------------------------------------------- Lemma 8.9
hdr("Lemma 8.9 (linear term) auxiliary inequalities")
f = lambda t: t ** 2 + mp.mpf("4.1") * t - t * log(3 * t) - 4 * log(2 * t)
tm = mp.findroot(lambda t: mp.diff(f, t), 1.5)
print("min_{t>=1} [t^2+4.1t - t log(3t) - 4 log(2t)]: f(1) =", mp.nstr(f(1), 10),
      " critical point", mp.nstr(tm, 8), "value", mp.nstr(f(tm), 10))
print("4.1^2 - 4*4.21 =", mp.nstr(mp.mpf("4.1") ** 2 - 4 * mp.mpf("4.21"), 6))
print("1 + 15^(1/3) =", mp.nstr(1 + mp.mpf(15) ** (mp.mpf(1) / 3), 10), " exact ||1+Z^2||_3 = 28^(1/3) =",
      mp.nstr(mp.mpf(28) ** (mp.mpf(1) / 3), 10), " 13*3.467 =", 13 * 3.467)
print("max_{0<t<1} t^{1-d} log(1/t) = 1/(e(1-d)) at d=1/2:", mp.nstr(1 / (e * mp.mpf("0.5")), 8))

# ---------------------------------------------------------------- Lemma 8.7
hdr("Lemma 8.7 (affine functions)")
k2 = 2 * Ncdf(1) - 1 - 2 * rho(1)
k0 = mp.quad(lambda x: (1 - x ** 2) ** 2 * rho(x), [-1, 1])
print("kappa_2 =", mp.nstr(k2, 12), " kappa_0 =", mp.nstr(k0, 12), " 2 kappa_2 =", mp.nstr(2 * k2, 12))
for p in [mp.mpf("1.9"), mp.mpf("1.95"), mp.mpf("1.999999")]:
    d = 2 - p
    print(f"p={p}: p*0.397496/2^(4+delta) = {mp.nstr(p*mp.mpf('0.397496')/2**(4+d), 10)}")

def Phi_affine(a, p):
    a = mp.mpf(a)
    Ea = mp.quad(lambda x: abs(a + x) ** p * rho(x), [-mp.inf, -a, mp.inf])
    return 1 + abs(a) ** p - Ea

for p in [mp.mpf("1.9"), mp.mpf("1.99")]:
    d = 2 - p
    vals = [(a, Phi_affine(a, p) / d) for a in [0, 0.25, 0.5, 0.75, 0.99, 1, 1.5, 3, 10]]
    print(f"p={p}: Phi_p(a+Z)/delta:", ", ".join(f"a={a}:{mp.nstr(v,6)}" for a, v in vals))

# ---------------------------------------------------------------- Prop 8.8
hdr("Proposition 8.8 (mean-zero derivative)")
thr = log(2) / log(16 * sqrt(pi / 2))
print("16 sqrt(pi/2) =", mp.nstr(16 * sqrt(pi / 2), 10), " log2/log(16 sqrt(pi/2)) =", mp.nstr(thr, 10),
      " p threshold =", mp.nstr(2 - thr, 10))
print("factor at p=1.769: 0.5*(16 sqrt(pi/2))^(0.231) =", mp.nstr(mp.mpf("0.5") * (16 * sqrt(pi / 2)) ** mp.mpf("0.231"), 10))
print("Mills ratio at 0: Nbar(0)/rho(0) =", mp.nstr((1 - Ncdf(0)) / rho(0), 10), " sqrt(pi/2) =", mp.nstr(sqrt(pi / 2), 10))

# ---------------------------------------------------------------- Lemma 8.3
hdr("Lemma 8.3 constants")
print("2^{3/2} - 5/2 =", mp.nstr(2 ** mp.mpf(1.5) - mp.mpf(2.5), 8), " (3/8) 2^{-1/2} =",
      mp.nstr(mp.mpf(3) / 8 / sqrt(2), 8))
umin = mp.mpf(3) / 4
print("min_u (1-u)^2 + u/2 =", mp.nstr((1 - umin) ** 2 + umin / 2, 8), "= 7/16")
worst = mp.inf
for p in [mp.mpf("1.5"), mp.mpf("1.7"), mp.mpf("1.9"), mp.mpf("1.999")]:
    d = 2 - p
    for k in range(1, 4001):
        s = mp.mpf(k) / 200 - 10
        if s == 0:
            continue
        Q = abs(1 + s) ** p - 1 - p * s
        lb = p * (p - 1) / 2 * 2 ** (-d) * s ** 2 if abs(s) <= 1 else abs(s) ** p / 4
        worst = min(worst, Q / lb)
print("min Q(s)/lower bound of Lemma 8.3(c) over p in {1.5,1.7,1.9,1.999}, |s|<=10:", mp.nstr(worst, 8), "(>= 1)")
worst = mp.mpf(0)
for p in [mp.mpf("1.01"), mp.mpf("1.5"), mp.mpf("1.9"), mp.mpf("1.999")]:
    d = 2 - p
    for y in [mp.mpf(x) for x in (-3, -1, -0.5, -0.1, 0.1, 0.5, 1, 3)]:
        for k in range(-300, 301):
            hh = mp.mpf(k) / 20
            if hh == 0:
                continue
            R = abs(y + hh) ** p - abs(y) ** p - p * mp.sign(y) * abs(y) ** (p - 1) * hh
            worst = max(worst, R / (2 ** d * abs(hh) ** p))
print("max R(y,h)/(2^delta |h|^p), 1<p<2 sample:", mp.nstr(worst, 8), "(<= 1)")

# ---------------------------------------------------------------- Prop 8.11 and Thm G
hdr("Proposition 8.11 and the proof of Theorem G: constants")
c1 = mp.mpf("0.044")
print("(pi/2) 2^{1/p} * 2 at p=3/2 =", mp.nstr(pi * 2 ** (mp.mpf(2) / 3), 8), "(<= 5)")
print("2^{1/2} (pi/2)^2 * 2 =", mp.nstr(sqrt(2) * (pi / 2) ** 2 * 2, 8), "(<= 7)")
print("p*45.1*5 < 2*45.1*5 =", 2 * 45.1 * 5, "= C_4")
eps2 = c1 / 224
print("eps_2 = c1/224 =", mp.nstr(eps2, 8), " 56 eps_2 =", mp.nstr(56 * eps2, 8), "= c1/4 =", mp.nstr(c1 / 4, 8))
for d in [mp.mpf("0.1"), mp.mpf("0.01"), mp.mpf("1e-6")]:
    print(f"delta={mp.nstr(d,3)}: (4 eps_2 delta)^(-delta/2) = {mp.nstr((4*eps2*d)**(-d/2), 8)} (<= 2 needed)")
C4 = mp.mpf(451)
print("regime 1 linear-term condition delta <= c1^2/(16 C4^2 eps2) =", mp.nstr(c1 ** 2 / (16 * C4 ** 2 * eps2), 6))
print("regime 2 condition delta <= c1/(2 C4^2) =", mp.nstr(c1 / (2 * C4 ** 2), 6))
c = c1 / 4
print("Theorem G: c = c1/4 =", mp.nstr(c, 6), "; c1/2 - (5/4)c =", mp.nstr(c1 / 2 - mp.mpf(5) / 4 * c, 6),
      "> 0; largest admissible c = (2/5)c1 =", mp.nstr(2 * c1 / 5, 6))
