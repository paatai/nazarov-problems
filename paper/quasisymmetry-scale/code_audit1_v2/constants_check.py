"""Auditor 1 (v2): independent checks of numerical constants in main.tex, Sections 6-8 and Remark 8.8."""
import mpmath as mp

mp.mp.dps = 30
pi = mp.pi

print("== (6.8)/(6.9) chain ==")
c0 = 1 / (2 * mp.sqrt(3 * pi))
print("1/(2 sqrt(3 pi)) =", c0, "< 0.16288:", c0 < mp.mpf("0.16288"))
g1_exact = (4 * pi / 3) * c0 * mp.sqrt(2 * pi)
g1_paper = (4 * pi / 3) * mp.mpf("0.16288") * mp.sqrt(2 * pi)
print("||g||_1 coefficient: exact", g1_exact, " with 0.16288:", g1_paper, " <= 1.72:", g1_paper <= 1.72, " <= 1.71:", g1_exact <= 1.71)
wginf = mp.mpf("0.16288") * (1 / mp.sqrt(mp.e) + 4 * pi / 3)
print("||wg||_inf coefficient", wginf, "<= 0.782:", wginf <= mp.mpf("0.782"))
wg1 = (4 * pi / 3) * mp.mpf("0.16288") * (2 + (4 * pi / 3) * mp.sqrt(2 * pi))
print("||wg||_1 coefficient", wg1, "<= 8.53:", wg1 <= mp.mpf("8.53"))
vb = 2 * mp.mpf("0.163") + mp.mpf("1.72") / pi
print("|v| coefficient", vb, "<= 0.88:", vb <= mp.mpf("0.88"))
zvb = mp.mpf("1.72") / pi + 2 * mp.mpf("0.782") + mp.mpf("8.53") / pi
print("|zeta v| coefficient", zvb, "<= 4.9:", zvb <= mp.mpf("4.9"))
u0 = mp.findroot(lambda u: u * mp.tanh(u) - 1, 1.2)
m = 2 * u0 / mp.cosh(u0)
print("2 max u/cosh u =", m, "< 1.3255:", m < mp.mpf("1.3255"))
s1 = (mp.mpf("1.3255") + 4 * pi / 3) / mp.sqrt(2 * pi)
print("(S1) coefficient", s1, "<= 2.2:", s1 <= mp.mpf("2.2"))
print("4/sqrt(pi) + 1.05 <= 5 :", 4 / mp.sqrt(pi) + mp.mpf("1.05"), "<= 5")
print("0.88 e^{-3} =", mp.mpf("0.88") * mp.e ** -3, "(<= 0.05)")
print("mollifier slope 1/(2pi/3 - 0.2) =", 1 / (2 * pi / 3 - mp.mpf("0.2")), "< 0.53")
print("exp(-1/t) gluing: max chi' = 2/(2pi/3) =", 2 / (2 * pi / 3))

print("\n== Section 8 constants ==")
print("27*1.0074/32 =", mp.mpf(27) * mp.mpf("1.0074") / 32, "< 0.85")
print("sum_{m>=N} 0.85^m = 0.85^N / 0.15 ; 1/0.15 =", 1 / mp.mpf("0.15"), "<= 7")
print("0.02/4.04 =", mp.mpf("0.02") / mp.mpf("4.04"), " = 1/", mp.mpf("4.04") / mp.mpf("0.02"))
for n in [30, 40, 50, 60]:
    lhs = 4.04 / mp.log(n)
    rhs = 8.1 / mp.log(n * (n + 1))
    print(f"  n={n}: n log n={float(n*mp.log(n)):.1f}  4.04/log n={float(lhs):.6f} <= 8.1/log lambda={float(rhs):.6f}: {lhs <= rhs}")
n = 1
while n * mp.log(n) < 202:
    n += 1
print("least n with n log n >= 202:", n)
n = 2
while not (4.04 / mp.log(n) <= 8.1 / mp.log(n * (n + 1))):
    n += 1
print("least n with 4.04/log n <= 8.1/log lambda_n:", n)

print("\n== Remark 8.8: k = 3, max of 2(cosh x' cos y' - 1) along [0, P_0] ==")
for k in [3, 4, 5]:
    s0 = (pi / 2) / mp.sin(pi / (2 * k))
    best = (mp.mpf(-10), None, None)
    for l in range(k):
        for i in range(0, 4001):
            t = s0 * i / 4000
            zeta = t * mp.expj(pi / (2 * k))
            w = mp.expj(-pi * l / k) * zeta
            val = 2 * (mp.cosh(w.real) * mp.cos(w.imag) - 1)
            if val > best[0]:
                best = (val, l, t)
    print(f"k={k}: s0={float(s0):.6f}; max = {float(best[0]):.6f} for factor l={best[1]} at |zeta|={float(best[2]):.4f}")

print("\n== k = 2 segment: |s(x+ix)| and cosh x cos x on [0, pi/2] ==")
mx = max(mp.cosh(mp.pi / 2 * i / 2000) * mp.cos(mp.pi / 2 * i / 2000) for i in range(2001))
print("max cosh x cos x on [0,pi/2] =", mx)
for A in [1, 1.5, 3, 6]:
    A = mp.mpf(A)
    best = 0
    for i in range(1, 801):
        x = (pi / 2) * i / 800
        w = mp.mpc(x, x)
        Z = -2j * A * mp.sinh(w / 2)
        best = max(best, abs(mp.erf(Z)))
    print(f"A={float(A)}: max |s(x+ix)| on (0,pi/2] = {float(best):.6f} (paper bound 2)")
for A in [1, 1.5, 3, 6]:
    A = mp.mpf(A)
    best = max(abs(mp.erf(2 * A * mp.sin(mp.pi / 2 * i / 800 / 2))) for i in range(801))
    print(f"A={float(A)}: max |s(iy)| on [0,pi/2] = {float(best):.6f} (paper bound 1)")

print("\n== Bessel facts ==")
for k in range(1, 7):
    jk = mp.besseljzero(k, 1)
    print(f"j_{k},1 = {float(jk):.6f} > k: {jk > k}; McMahon-type k + a k^(1/3) = {float(k + mp.mpf('1.8557571') * k ** (mp.mpf(1)/3)):.4f}")
print("j_{0,1} =", mp.besseljzero(0, 1), " j_{1,1} =", mp.besseljzero(1, 1))
