"""Paper audit 1 of v2, re-review round 1: numerical check of the sentence inserted at v2/main.tex l. 1299
(first weight of Theorem C not doubling).  Single-threaded mpmath; evidence only.

Notation of Section 5: m(r) = log(e/r)^(-1/2), nu([1-r,1)) = m(r), i.e. dnu = m'(s) ds in s = 1-rho;
w = w_0 + |1+t|^2/4, w_0 = int P_rho dnu.  J = {delta <= theta <= 3 delta}, 2J = {0 <= theta <= 4 delta}, 0 < delta <= 1/8.
Claims checked:
  (a) |1-rho e^{i theta}|^2 >= 4 rho theta^2/pi^2 on |theta| <= pi;
  (b) int_{2J} P_rho dm >= 1/2 - pi/14 >= 1/4 for s <= delta;
  (c) on J: P_rho <= 3 (rho <= 1/2), P_rho <= min(pi^2 s/delta^2, 2/s) (rho > 1/2);
  (d) int_J w dm <= 4 delta + 3 m(delta)^3 <= 7 m(delta)^3, and the split bound used in the report;
  (e) int_{2J} w dm >= (1/28) log(e/delta) int_J w dm.
"""
import mpmath as mp

mp.mp.dps = 30
fails = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))
    if not ok:
        fails.append(name)


def m(r):
    return mp.log(mp.e / r) ** mp.mpf(-0.5)


def arc_P_s(s, a, b):
    k = (2 - s) / s
    return (mp.atan(k * mp.tan(b / 2)) - mp.atan(k * mp.tan(a / 2))) / mp.pi


def w0_arc(a, b, delta):
    f = lambda x: arc_P_s(mp.e ** (-x), a, b) / (2 * (1 + x) ** mp.mpf(1.5))
    L = mp.log(1 / delta)
    pts = sorted(set([mp.mpf(0), L / 2, max(L - 3, 0), L, L + 3, 2 * L, 4 * L, mp.inf]))
    return mp.quad(f, pts)


def extra_arc(a, b):
    return mp.quad(lambda t: mp.cos(t / 2) ** 2, [a, b]) / (2 * mp.pi)


# (a) on a grid
ok = True
for rho in [mp.mpf(j) / 50 for j in range(0, 50)] + [1 - mp.mpf(10) ** (-k) for k in range(2, 12)]:
    for th in [mp.pi * j / 400 for j in range(-400, 401)]:
        ok &= abs(1 - rho * mp.e ** (1j * th)) ** 2 >= 4 * rho * th ** 2 / mp.pi ** 2 - mp.mpf(10) ** -25
check("(a) |1-rho e^{i theta}|^2 >= 4 rho theta^2/pi^2 (grid)", ok)

# (b) min over s <= delta of int_{2J} P_rho dm ; the integral decreases in s here, worst case s = delta
ok = True
worst = mp.mpf(1)
for delta in [mp.mpf(1) / 8, mp.mpf(1) / 16, mp.mpf(10) ** -2, mp.mpf(10) ** -4, mp.mpf(10) ** -8, mp.mpf(10) ** -16]:
    for frac in [mp.mpf(1), mp.mpf(1) / 2, mp.mpf(1) / 10, mp.mpf(10) ** -3, mp.mpf(10) ** -9]:
        s = delta * frac
        val = arc_P_s(s, 0, 4 * delta)
        worst = min(worst, val)
        ok &= val >= mp.mpf(1) / 2 - mp.pi / 14
check("(b) int_{2J} P_rho dm >= 1/2 - pi/14 for s <= delta", ok, "min found " + mp.nstr(worst, 6))
check("(b) 1/2 - pi/14 >= 1/4", mp.mpf(1) / 2 - mp.pi / 14 >= mp.mpf(1) / 4, mp.nstr(mp.mpf(1) / 2 - mp.pi / 14, 6))

# (c) on J
ok = True
for delta in [mp.mpf(1) / 8, mp.mpf(10) ** -3, mp.mpf(10) ** -9]:
    for th in [delta * (1 + 2 * mp.mpf(j) / 40) for j in range(41)]:
        for rho in [mp.mpf(j) / 40 for j in range(0, 40)] + [1 - delta * mp.mpf(10) ** (-k) for k in range(0, 6)] + [1 - delta * 10 ** k for k in range(1, 3) if delta * 10 ** k < 1]:
            P = (1 - rho ** 2) / abs(1 - rho * mp.e ** (1j * th)) ** 2
            s = 1 - rho
            if rho <= mp.mpf(1) / 2:
                ok &= P <= 3
            else:
                ok &= P <= min(mp.pi ** 2 * s / delta ** 2, 2 / s) * (1 + mp.mpf(10) ** -20)
check("(c) bounds for P_rho on J (grid)", ok)

# (d), (e): exact arc integrals
print(" delta      int_J w        4d+3m^3      7m^3      int_2J w     m/4        ratio    log(e/d)/28")
okd = oke = ok7 = True
for delta in [mp.mpf(1) / 8, mp.mpf(1) / 10, mp.mpf(1) / 20, mp.mpf(10) ** -2, mp.mpf(10) ** -3, mp.mpf(10) ** -4,
              mp.mpf(10) ** -6, mp.mpf(10) ** -8, mp.mpf(10) ** -12, mp.mpf(10) ** -16, mp.mpf(10) ** -32]:
    wJ = w0_arc(delta, 3 * delta, delta) + extra_arc(delta, 3 * delta)
    w2J = w0_arc(0, 4 * delta, delta) + extra_arc(0, 4 * delta)
    b1 = 4 * delta + 3 * m(delta) ** 3
    b2 = 7 * m(delta) ** 3
    okd &= wJ <= b1
    ok7 &= b1 <= b2
    oke &= w2J >= m(delta) / 4 and w2J / wJ >= mp.log(mp.e / delta) / 28
    print(f" {mp.nstr(delta, 3):>8} {mp.nstr(wJ, 6):>12} {mp.nstr(b1, 6):>12} {mp.nstr(b2, 6):>10} {mp.nstr(w2J, 6):>12} {mp.nstr(m(delta) / 4, 6):>10} {mp.nstr(w2J / wJ, 6):>9} {mp.nstr(mp.log(mp.e / delta) / 28, 6):>9}")
check("(d) int_J w dm <= 4 delta + 3 m(delta)^3", okd)
check("(d) 4 delta + 3 m^3 <= 7 m^3 (sampled)", ok7)
# 4 delta <= 4 m^3 on (0,1/8]: delta log^{3/2}(e/delta) increasing, value at 1/8:
g = mp.mpf(1) / 8 * mp.log(8 * mp.e) ** mp.mpf(1.5)
check("(d) delta log^{3/2}(e/delta) <= 1 on (0,1/8] (max at 1/8)", g <= 1, mp.nstr(g, 6))
check("(e) int_2J w >= m/4 and ratio >= log(e/delta)/28", oke)

# Rigorous split used in the report: int_J w <= (pi/2 + 2^{3/2}/pi) m^3 + log(2e)^{-3/2} sqrt(delta)/pi + 4 delta/pi
A = mp.pi / 2 + 2 ** mp.mpf(1.5) / mp.pi
Bc = mp.log(2 * mp.e) ** mp.mpf(-1.5) / mp.pi
f = lambda L: mp.e ** ((1 - L) / 2) * L ** mp.mpf(1.5)  # sqrt(delta) * m(delta)^{-3}, L = log(e/delta) >= 1+log 8
Lmin = 1 + mp.log(8)
check("split: sqrt(delta) m^-3 decreasing for L >= 3 and L_min > 3", Lmin > 3, mp.nstr(Lmin, 6))
tot = A + Bc * f(Lmin)
check("split: A + Bc*max(sqrt(delta)/m^3) <= 3, and 4/pi <= 4", tot <= 3, "A=" + mp.nstr(A, 6) + " total m^3-coefficient " + mp.nstr(tot, 6))

print()
print("FAILED:", fails if fails else "none")
