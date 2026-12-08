"""Audit 1: independent check of every decimal printed in main.tex.

Single-threaded; needs mpmath only.  Run:  python3 numbers_check.py > numbers_check.txt
For each printed lower bound we check printed <= true value and printed == true value truncated
to the printed number of digits ("rounded down").  For values printed with "..." we check that the
printed digits are a prefix of the true decimal expansion.
"""
import mpmath as mp

mp.mp.dps = 40
fails = 0


def rho(m, s):
    m, s = mp.mpf(m), mp.mpf(s)
    return mp.gamma((m - s) / 2) * mp.gamma((m + 1) / 2) / (mp.gamma(m / 2) * mp.gamma((m + 1 - s) / 2))


def check_floor(label, true, printed):
    """printed is a string such as '1.5707'; it must equal true truncated to that many decimals."""
    global fails
    k = len(printed.split(".")[1]) if "." in printed else 0
    trunc = mp.floor(true * 10 ** k) / 10 ** k
    ok = mp.mpf(printed) <= true and abs(mp.mpf(printed) - trunc) < mp.mpf(10) ** (-k - 5)
    fails += not ok
    print(f"{'OK ' if ok else 'BAD'} {label:<34} true={mp.nstr(true, 15):<20} printed={printed:<10} truncated={mp.nstr(trunc, k + 3)}")


def check_prefix(label, true, printed):
    """printed '1.86209588' followed by '...' in the paper: digits must be a prefix of true."""
    global fails
    k = len(printed.split(".")[1])
    trunc = mp.floor(true * 10 ** k) / 10 ** k
    ok = abs(mp.mpf(printed) - trunc) < mp.mpf(10) ** (-k - 5)
    fails += not ok
    print(f"{'OK ' if ok else 'BAD'} {label:<34} true={mp.nstr(true, 15):<20} printed={printed}...")


print("== Table 1 (main.tex l. 452-470): rho_m(s) and (1+rho^2)^(1/2), rounded down ==")
table = [(2, "1", "1.5707", "1.8620"), (2, "1.25", "1.9279", "2.1718"), (2, "1.5", "2.6220", "2.8062"),
         (2, "1.75", "4.6543", "4.7605"), (2, "1.9", "10.676", "10.723"), (3, "2", "2", "2.2360"),
         (1, "0.5", "1.6692", "1.9458"), (1, "0.75", "2.9630", "3.1272"), (1, "0.9", "6.7970", "6.8701"),
         (1, "0.99", "64.102", "64.109")]
for m, s, pr, pc in table:
    r = rho(m, s)
    check_floor(f"rho_{m}({s})", r, pr)
    check_floor(f"(1+rho_{m}({s})^2)^1/2", mp.sqrt(1 + r ** 2), pc)
print("exact checks: rho_2(1)-pi/2 =", mp.nstr(rho(2, 1) - mp.pi / 2, 3), "; rho_3(2)-2 =", mp.nstr(rho(3, 2) - 2, 3),
      "; rho_3(1)-4/pi =", mp.nstr(rho(3, 1) - 4 / mp.pi, 3))
print("pi/2 exact:", mp.nstr(mp.pi / 2, 12), " sqrt5:", mp.nstr(mp.sqrt(5), 12))

print("\n== Constants quoted with '...' ==")
c31 = mp.sqrt(1 + mp.pi ** 2 / 4)
check_prefix("(1+pi^2/4)^1/2 (Thm C, l. 116)", c31, "1.86209")
check_prefix("(1+pi^2/4)^1/2 (Table caption)", c31, "1.86209588")
check_prefix("(1+pi^2/4)^1/2 (A.3)", c31, "1.8620958")
check_floor("abstract: (1+pi^2/4)^1/2 > 1.8620", c31, "1.8620")
check_prefix("rho_2(1) (A.5)", rho(2, 1), "1.5707")
check_prefix("rho_2(1.5) (A.5)", rho(2, "1.5"), "2.6220")
check_prefix("rho_2(1.8) (A.5)", rho(2, "1.8"), "5.6615")
check_prefix("2 pi (A.2)", 2 * mp.pi, "6.2831")
check_prefix("pi^2 (A.2)", mp.pi ** 2, "9.8696")
check_prefix("pi/2 (A.2)", mp.pi / 2, "1.5707")

print("\n== Lemma 2.6 asymptotics: (m-s) rho_m(s) at m-s = 1e-12 vs 2 Gamma((m+1)/2)/(sqrt(pi) Gamma(m/2)) ==")
for m in (1, 2, 3):
    e = mp.mpf("1e-12")
    pred = 2 * mp.gamma(mp.mpf(m + 1) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(m) / 2))
    print(f"m={m}: {mp.nstr(e * rho(m, m - e), 12)} vs {mp.nstr(pred, 12)}   (m=1: 2/pi={mp.nstr(2 / mp.pi, 12)}; m=2: 1)")

print("\n== N_0 and c_F (Lemma 4.1(d), Prop 4.4(a), Remark 4.5): N_0(2,1)=pi^2, c_F(2,1)=2 pi ==")
N0 = lambda m, s: mp.pi ** (mp.mpf(m + 1) / 2) * mp.gamma(mp.mpf(s) / 2) / (mp.gamma(mp.mpf(m) / 2) * mp.gamma((mp.mpf(s) + 1) / 2))
print("N0(2,1)-pi^2 =", mp.nstr(N0(2, 1) - mp.pi ** 2, 3), "; N0(2,1)/rho_2(1) - 2pi =", mp.nstr(N0(2, 1) / rho(2, 1) - 2 * mp.pi, 3))
for m, s in [(1, "0.5"), (2, "1.5"), (3, "2.5")]:
    s = mp.mpf(s)
    direct = mp.quad(lambda r: r ** (s - m) * (1 + r ** 2) ** (-(s + 1) / 2) * r ** (m - 1), [0, 1, mp.inf])
    area = 2 * mp.pi ** (mp.mpf(m) / 2) / mp.gamma(mp.mpf(m) / 2)
    print(f"N0({m},{mp.nstr(s, 3)}): closed {mp.nstr(N0(m, s), 15)}  polar quadrature {mp.nstr(area * direct, 15)}")

print("\n== Moments of P_1 (Lemma 3.1) and kernel identity (I0) at m=1 by quadrature ==")
for m, s in [(1, "0.5"), (1, "0.9")]:
    s = mp.mpf(s)
    a = m + 1 - s
    c = mp.gamma((m + a) / 2) / (mp.pi ** (mp.mpf(m) / 2) * mp.gamma(a / 2))
    P = lambda v, t=1: c * t ** a / (v ** 2 + t ** 2) ** ((m + a) / 2)
    mom1 = 2 * mp.quad(lambda v: P(v) * v, [0, 1, mp.inf])
    print(f"m=1 s={mp.nstr(s, 3)}: int P_1|v| = {mp.nstr(mom1, 15)}  rho_1 = {mp.nstr(rho(1, s), 15)}")
    for w, t in [(mp.mpf("0.7"), mp.mpf("0.3")), (mp.mpf(2), mp.mpf("1.5"))]:
        lhs = mp.quad(lambda v: P(v, t) * abs(w - v) ** (1 - s), [-mp.inf, -1, 0, w, w + 1, mp.inf])
        rhs = (w ** 2 + t ** 2) ** ((1 - s) / 2)
        lhs1 = mp.quad(lambda v: P(v, t) * mp.sign(w - v) * abs(w - v) ** (-s), [-mp.inf, -1, 0, w, w + 1, mp.inf])
        rhs1 = w * (w ** 2 + t ** 2) ** (-(s + 1) / 2)
        lhs2 = mp.quad(lambda v: P(v, t) * v * mp.sign(w - v) * abs(w - v) ** (-s), [-mp.inf, -1, 0, w, w + 1, mp.inf])
        rhs2 = -t ** 2 * (w ** 2 + t ** 2) ** (-(s + 1) / 2)
        print(f"   w={mp.nstr(w, 3)} t={mp.nstr(t, 3)}: (I0) {mp.nstr(lhs - rhs, 3)}  (I1) {mp.nstr(lhs1 - rhs1, 3)}  (I2) {mp.nstr(lhs2 - rhs2, 3)}")

print("\n== Corollary 3.6 (m=1 contrast): Theta_1(s) > rho_1(s)? sup over (a,b) on the unit circle ==")
for s in ("0.3", "0.5"):
    s = mp.mpf(s)
    a_ = 2 - s
    c = mp.gamma((1 + a_) / 2) / (mp.sqrt(mp.pi) * mp.gamma(a_ / 2))
    P = lambda u: c / (u ** 2 + 1) ** ((1 + a_) / 2)
    best = 0
    for k in range(0, 41):
        ph = mp.pi / 2 * k / 40
        a, b = mp.cos(ph), mp.sin(ph)
        val = mp.quad(lambda u: P(u) * abs(a + b * u), [-mp.inf, -a / b if b else -1, 0, mp.inf]) if b else a
        best = max(best, val)
    print(f"s={mp.nstr(s, 3)}: max_(a,b) int P_1|a+bu| = {mp.nstr(best, 10)}  rho_1(s) = {mp.nstr(rho(1, s), 10)}")

print("\n== Remark 6.2 and A.6: the uniform sphere ==")
g = lambda R: 1 / R + (R ** 2 - 1) / (2 * R ** 2) * mp.log((R + 1) / (R - 1))
g65 = g(mp.mpf(6) / 5)
print("g(6/5) - (5/6 + 11/72 log 11) =", mp.nstr(g65 - (mp.mpf(5) / 6 + mp.mpf(11) / 72 * mp.log(11)), 3))
gint = mp.quad(lambda t: (mp.mpf(6) / 5 - t) / ((mp.mpf(6) / 5) ** 2 + 1 - 2 * mp.mpf(6) / 5 * t), [-1, 1])
print("g(6/5) from the integral definition minus closed form:", mp.nstr(gint - g65, 3))
check_prefix("g(6/5)", g65, "1.199678")
check_floor("g(6/5) >= 1.19967", g65, "1.19967")
Rstar = mp.findroot(lambda R: mp.diff(g, R), mp.mpf("1.2"))
print("argmax g =", mp.nstr(Rstar, 15), " max g =", mp.nstr(g(Rstar), 15),
      " root of R tanh R = 1:", mp.nstr(mp.findroot(lambda R: R * mp.tanh(R) - 1, 1.2), 15))
check_prefix("max g (Rem 6.2, A.6)", g(Rstar), "1.1996786")
check_prefix("argmax g (A.6)", Rstar, "1.1996786")
print("g(1+) =", mp.nstr(g(mp.mpf(1) + mp.mpf("1e-20")), 10), "; g(R)->1 as R->1 (field M/2 on S).")

print("\n== Theorem D, Step 4 numbers ==")
far = mp.sqrt(2) * (5 + 4 / mp.e)
print("far part constant sqrt2(5+4/e) =", mp.nstr(far, 10), "< 9.16:", far < mp.mpf("9.16"))
print("4 sqrt2 + 4 sqrt2/e + sqrt2 =", mp.nstr(4 * mp.sqrt(2) + 4 * mp.sqrt(2) / mp.e + mp.sqrt(2), 10))
print("total 1 + 9 + far =", mp.nstr(1 + 9 + far, 10), "; 1 + 9 + 9.16 = 19.16 < 19.2")
print("max of d log(1/d) on (0,1/2):", mp.nstr(mp.findroot(lambda d: -mp.log(d) - 1, 0.3), 6), "= 1/e; value", mp.nstr(1 / mp.e, 8))
print("layer cake (far part): int_{2d}^2 2r^-3 (tau r + M r^2/4) dr + int_2^inf 2M r^-3 dr, d=0.1, tau=M=1:")
d = mp.mpf("0.1")
lc = mp.quad(lambda r: 2 / r ** 3 * (r + r ** 2 / 4), [2 * d, 2]) + mp.quad(lambda r: 2 / r ** 3, [2, mp.inf])
print("   exact", mp.nstr(lc, 10), " bound tau/d + (M/2)log(1/d) + M/4 =", mp.nstr(1 / d + mp.log(1 / d) / 2 + mp.mpf(1) / 4, 10))
print("near-part cap integral: int over cap of radius d about y of |y-z|^-1 = 2 pi d (sigma{|z-y|<r} = pi r^2)")

print("\n== Section 7 constants ==")
C1 = lambda d, s: mp.mpf(7) / 3 * 4 ** s + 8 * max(1, s) * 4 ** (d + 1) + (s + 1) * max(1, s) * 2 ** s
c2 = lambda d, s: d * 2 ** (s + 1) / mp.mpf(d - s - 1)
check_prefix("C_1(3,1)", C1(3, 1), "2061.33")
print("c_2(3,1) =", c2(3, 1), "; 1 + 4 C_1(3,1) =", mp.nstr(1 + 4 * C1(3, 1), 10), "< 8300:", 1 + 4 * C1(3, 1) < 8300)
print("4^s/D < 1/4 for s<d (D=4^(d+1)): 4^(s-d-1) < 4^-1 iff s < d.  Geometric sum 1/(1-1/4)+1 = 7/3.")
print("Prop 8.2: eps_0<=1/40, lambda>=1/8: lambda - eps_0 >=", mp.mpf(1) / 8 - mp.mpf(1) / 40, "= 1/10;  10*c_2 = 120")

print("\n== Appendix A.2: Q(eps) at (m,s)=(2,1), g(tau)=(1-|tau|)_+ ==")
mp.mp.dps = 20


def gg(t):
    return max(0, 1 - abs(t))


for eps, pF, pN, pQ in [(1, "3.2052", "2.9158", "0.9097"), (0.5, "4.3257", "4.9630", "1.1473"),
                        (0.25, "5.2088", "7.0496", "1.3534"), (0.1, "5.8477", "8.7186", "1.4910")]:
    eps = mp.mpf(eps)
    lo, hi = mp.exp(-1 / eps), mp.exp(1 / eps)
    # |F(rho)| = (2 pi / rho) int_0^rho g(eps log r) dr ; substitute r = e^u
    F = lambda R: 2 * mp.pi / R * mp.quad(lambda u: gg(eps * u) * mp.exp(u), [-1 / eps, min(mp.log(R), 0), mp.log(R)]) if R > lo else 0
    N = lambda t: 2 * mp.pi * t * mp.quad(lambda u: gg(eps * u) * mp.exp(u) / (mp.exp(2 * u) + t ** 2), [-1 / eps, 0, 1 / eps])
    Fmax = -mp.findroot(lambda x: 0, 0) if False else None
    # maximize on a log grid and refine with golden-section
    def maxlog(fun, a, b):
        xs = [a + (b - a) * i / 60 for i in range(61)]
        vals = [fun(mp.exp(x)) for x in xs]
        i = max(range(61), key=lambda j: vals[j])
        l, r = xs[max(i - 1, 0)], xs[min(i + 1, 60)]
        phi = (mp.sqrt(5) - 1) / 2
        for _ in range(40):
            x1, x2 = r - phi * (r - l), l + phi * (r - l)
            if fun(mp.exp(x1)) < fun(mp.exp(x2)):
                l = x1
            else:
                r = x2
        return fun(mp.exp((l + r) / 2))
    Fm = maxlog(F, -1 / eps + mp.mpf("0.01"), 1 / eps + 2)
    Nm = maxlog(N, -1 / eps - 1, 1 / eps + 1)
    print(f"eps={mp.nstr(eps, 3):<5} max|F|={mp.nstr(Fm, 8)} (printed {pF})  max N={mp.nstr(Nm, 8)} (printed {pN})"
          f"  Q={mp.nstr(Nm / Fm, 8)} (printed {pQ})")

print("\nFAILURES:", fails)
