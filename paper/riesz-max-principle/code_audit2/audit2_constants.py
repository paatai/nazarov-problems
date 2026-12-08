"""Paper audit 2: independent checks of the closed-form constants (evidence only).

Single-threaded (mpmath, scipy).  Run:  OMP_NUM_THREADS=1 python3 audit2_constants.py
"""
import math

import mpmath as mp
from scipy.integrate import quad

mp.mp.dps = 40


def rho(m, s):
    m, s = mp.mpf(m), mp.mpf(s)
    return mp.gamma((m - s) / 2) * mp.gamma((m + 1) / 2) / (mp.gamma(m / 2) * mp.gamma((m + 1 - s) / 2))


def rho_via_moment(m, s):
    """int_{R^m} P_1(v)|v| dv computed from the definition of P_1 (independent of the Gamma algebra)."""
    m, s = mp.mpf(m), mp.mpf(s)
    a = m + 1 - s
    c = mp.gamma((m + a) / 2) / (mp.pi ** (m / 2) * mp.gamma(a / 2))
    area = 2 * mp.pi ** (m / 2) / mp.gamma(m / 2)
    # on [1, inf): r^m (1+r^2)^{-(m+a)/2} = r^{-1-k} (1+r^{-2})^{-(m+a)/2}, k = m-s; substitute u = r^{-k}
    k = m - s
    head = mp.quad(lambda r: r ** m * (1 + r * r) ** (-(m + a) / 2), [0, 1])
    tail = mp.quad(lambda u: (1 + u ** (2 / k)) ** (-(m + a) / 2), [0, 1]) / k
    return c * area * (head + tail)


def floor_dec(x, k):
    return mp.floor(x * 10 ** k) / 10 ** k


print("== Table 1 and the decimals of the text (rounded down) ==")
table = [(2, 1, "pi/2>1.5707", "1.8620"), (2, 1.25, "1.9279", "2.1718"), (2, 1.5, "2.6220", "2.8062"),
         (2, 1.75, "4.6543", "4.7605"), (2, 1.9, "10.676", "10.723"), (3, 2, "2", "2.2360"),
         (1, 0.5, "1.6692", "1.9458"), (1, 0.75, "2.9630", "3.1272"), (1, 0.9, "6.7970", "6.8701"),
         (1, 0.99, "64.102", "64.109")]
for m, s, r_txt, c_txt in table:
    r = rho(m, mp.mpf(str(s)))
    c = mp.sqrt(1 + r * r)
    rm = rho_via_moment(m, mp.mpf(str(s)))
    r_claim = mp.mpf(r_txt.split(">")[-1]) if r_txt != "2" else mp.mpf(2)
    c_claim = mp.mpf(c_txt)
    ok_r = r_claim <= r and r - r_claim < mp.mpf(10) ** (-(len(r_txt.split(">")[-1].split(".")[-1]) if "." in r_txt else 0))
    ok_c = c_claim <= c and c - c_claim < mp.mpf(10) ** (-len(c_txt.split(".")[-1]))
    print(f"m={m} s={s:<5} rho={mp.nstr(r, 15):<20} (moment quad {mp.nstr(rm, 15)})  claim {r_txt:<12} ok={ok_r}"
          f" | (1+rho^2)^1/2={mp.nstr(c, 15):<20} claim {c_txt:<8} ok={ok_c}")
print("(1+pi^2/4)^1/2 =", mp.nstr(mp.sqrt(1 + mp.pi ** 2 / 4), 20), " (paper: 1.86209588..., >1.8620)")
print("rho_2(1.8) =", mp.nstr(rho(2, mp.mpf("1.8")), 15), " (paper A.5: 5.6615...)")
print("rho_2(1.5) =", mp.nstr(rho(2, mp.mpf("1.5")), 15), " (paper A.5: 2.6220...)")
print("rho_3(1) - 4/pi =", mp.nstr(rho(3, 1) - 4 / mp.pi, 5), "; rho_3(2) =", mp.nstr(rho(3, 2), 10),
      "; rho_2(1) - pi/2 =", mp.nstr(rho(2, 1) - mp.pi / 2, 5))

print("\n== Lemma 2.6: monotonicity and asymptotics ==")
for m in (1, 2, 3, 4):
    vals = [rho(m, mp.mpf(m) * k / 200) for k in range(1, 200)]
    mono = all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
    e = mp.mpf("1e-8")
    pred = 2 * mp.gamma(mp.mpf(m + 1) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(m) / 2))
    print(f"m={m}: increasing on grid: {mono}; rho_m(0+) = {mp.nstr(rho(m, mp.mpf('1e-12')), 12)};"
          f" (m-s)rho_m(s) at m-s=1e-8: {mp.nstr(e * rho(m, m - e), 10)} vs predicted {mp.nstr(pred, 10)}")
print("rho_1 ~ 2/(pi(1-s)): 2/pi =", mp.nstr(2 / mp.pi, 10), "; rho_2 ~ 1/(2-s): coefficient 1")

print("\n== N_0 and c_F (Section 4) ==")


def N0(m, s):
    m, s = mp.mpf(m), mp.mpf(s)
    return mp.pi ** ((m + 1) / 2) * mp.gamma(s / 2) / (mp.gamma(m / 2) * mp.gamma((s + 1) / 2))


def N0_quad(m, s):
    m, s = mp.mpf(m), mp.mpf(s)
    area = 2 * mp.pi ** (m / 2) / mp.gamma(m / 2)
    return area * mp.quad(lambda r: r ** (s - 1) * (1 + r * r) ** (-(s + 1) / 2), [0, 1, mp.inf])


for m, s in [(1, 0.5), (2, 1), (2, 1.5), (3, 2.5)]:
    print(f"m={m} s={s}: N0 closed {mp.nstr(N0(m, s), 15)}  quad {mp.nstr(N0_quad(m, s), 15)}")


def cF_line_quad(s):
    """m = 1: c_F = -(field at y = 1 of |w|^{s-1} dw on R), computed as a principal-value-free integral:
    F(1) = lim_R int_{-R}^{R} |w|^{s-1} sgn(w-1)|w-1|^{-s} dw.  Split w<0, 0<w<1, w>1 and use the
    symmetric tail subtraction on |w|>2 (the w-odd part integrates to 0 over symmetric intervals)."""
    s = float(s)
    k = lambda u: math.copysign(abs(u) ** (-s), u)
    # |w|<2 part, absolutely convergent
    f = lambda w: abs(w) ** (s - 1) * k(w - 1)
    head = (quad(f, -2, 0, limit=400)[0] + quad(f, 0, 1, limit=400)[0] + quad(f, 1, 2, limit=400)[0])
    # |w|>=2 part: sum over w and -w of |w|^{s-1}[k(w-1)+k(-w-1)]
    tail = quad(lambda w: w ** (s - 1) * (k(w - 1) + k(-w - 1)), 2, math.inf, limit=400)[0]
    return -(head + tail)


for s in (0.3, 0.5, 0.9):
    print(f"m=1 s={s}: c_F quad {cF_line_quad(s):.12f}  N0/rho {float(N0(1, s) / rho(1, s)):.12f}")

print("\n== Theorem E constants ==")
C1 = lambda d, s: mp.mpf(7) / 3 * 4 ** s + 8 * max(1, s) * 4 ** (d + 1) + (s + 1) * max(1, s) * 2 ** s
print("C_1(3,1) =", mp.nstr(C1(3, 1), 12), "; 1+4C_1(3,1) =", mp.nstr(1 + 4 * C1(3, 1), 10),
      "; c_2(3,1) =", 3 * 2 ** 2 / (3 - 1 - 1))
print("Theorem D constant: 1 + 9 + sqrt2(5+4/e) =", mp.nstr(10 + mp.sqrt(2) * (5 + 4 / mp.e), 12))
g = lambda R: 1 / R + (R * R - 1) / (2 * R * R) * mp.log((R + 1) / (R - 1))
print("g(6/5) =", mp.nstr(g(mp.mpf(6) / 5), 15), "; 5/6+(11/72)log 11 =", mp.nstr(mp.mpf(5) / 6 + mp.mpf(11) / 72 * mp.log(11), 15))
Rs = mp.findroot(lambda R: R * mp.tanh(R) - 1, 1.2)
print("root of R tanh R = 1:", mp.nstr(Rs, 15), "; g(root) =", mp.nstr(g(Rs), 15),
      " (g' = 0 iff log((R+1)/(R-1)) = 2R iff R tanh R = 1, and then g = R)")
