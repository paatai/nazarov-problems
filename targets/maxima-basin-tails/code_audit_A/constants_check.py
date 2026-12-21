#!/usr/bin/env python3
"""Hostile audit A: every displayed numerical inequality of Section 5 of constructor_A.md, recomputed with mpmath
(60 digits).  Each line prints  lhs  rhs  OK/FAIL.  N-dependent inequalities are evaluated at N = 100 (the worst case:
each one is monotone in N, which is noted) and spot-checked at larger N; R-dependent ones at the worst R of the range
[1/2, sqrt(N)/3].  [exact arithmetic to 60 digits; this is a check of the written constants, not of the method]
Run:  nice -n 10 python3 constants_check.py > constants_check.txt
"""
import mpmath as mp

mp.mp.dps = 60
e = mp.e
fails = []


def chk(name, lhs, rhs, rel="<="):
    lhs, rhs = mp.mpf(lhs), mp.mpf(rhs)
    ok = (lhs <= rhs) if rel == "<=" else (lhs < rhs) if rel == "<" else (lhs >= rhs) if rel == ">=" else (lhs > rhs)
    print("  %-68s %-22s %s %-22s %s" % (name, mp.nstr(lhs, 10), rel, mp.nstr(rhs, 10), "OK" if ok else "FAIL"))
    if not ok:
        fails.append(name)


def section(t):
    print("\n" + t)


for N in (100, 101, 150, 1000, 10**6):
    N = mp.mpf(N)
    R = mp.sqrt(N) / 3  # worst R for the upper constraints
    erel = mp.mpf(2) ** (-N) / (100 * N)  # eps / R^N
    section("N = %d (R_max = sqrt(N)/3 = %s)" % (int(N), mp.nstr(R, 8)))
    # ---- 5.1 ----
    chk("5.1  e^u-1 <= 1.006u at u = 0.01 (convex, so on [0,0.01])", mp.e**0.01 - 1, 1.006 * 0.01)
    s = mp.mpf(0.5) - R * (mp.e ** (1 / N) - 1)
    chk("5.1  s = 1/2 - R(e^{1/N}-1) >= 0.4664", s, 0.4664, ">=")
    chk("5.1  1/0.4664 <= 2.15", 1 / mp.mpf(0.4664), 2.15)
    chk("5.1  2/0.4664^2 <= 9.21", 2 / mp.mpf(0.4664) ** 2, 9.21)
    # ---- 5.4 (worst case R = 1/2 for the g-terms) ----
    chk("5.4  1 - 2^-N - erel >= 0.99", 1 - mp.mpf(2) ** (-N) - erel, 0.99, ">=")
    chk("5.4  4N + 2.15/(100N) <= 4N + 1", 4 * N + 2.15 / (100 * N), 4 * N + 1)
    chk("5.4  (4N+1)/0.99 <= 5N", (4 * N + 1) / 0.99, 5 * N)
    chk("5.4  16N^2 + 9.21/(100N) <= 16N^2 + 1", 16 * N**2 + 9.21 / (100 * N), 16 * N**2 + 1)
    chk("5.4  (16N^2+1)/0.99 <= 17N^2", (16 * N**2 + 1) / 0.99, 17 * N**2)
    chk("5.4  17N^2 2^-N + 25N^2 4^-N <= 1/2", 17 * N**2 * mp.mpf(2) ** (-N) + 25 * N**2 * mp.mpf(4) ** (-N), 0.5)
    chk("5.4  5N 2^-N < 1/4", 5 * N * mp.mpf(2) ** (-N), 0.25, "<")
    chk("5.4  2.15/(0.99*100N) <= 1/(40N)  [|grad U(0)|]", 2.15 / (0.99 * 100 * N), 1 / (40 * N))
    # ---- 5.5 ----
    chk("5.5  e^{-0.7} <= 0.4966", mp.e ** (-0.7), 0.4966)
    chk("5.5  cos(1/2) > 0.4966", mp.cos(0.5), 0.4966, ">")
    chk("5.5  1/0.5034 <= 2.0137", 1 / mp.mpf(0.5034), 2.0137)
    chk("5.5  100(0.5034 - erel) >= 50.3", 100 * (mp.mpf(0.5034) - erel), 50.3, ">=")
    chk("5.5  (R^2/4) e^{-2/N} >= 0.06 at R = 1/2", mp.mpf(1) / 16 * mp.e ** (-2 / N), 0.06, ">=")
    chk("5.5  (2.15 + 2.0137)/50.3 < 1  [x-component, R<=N, t<=1]", (2.15 + 2.0137) / 50.3, 1, "<")
    chk("5.5  sin(1/2) >= 0.4794", mp.sin(0.5), 0.4794, ">=")
    chk("5.5  0.4794/1.4966^2 >= 0.214", 0.4794 / mp.mpf(1.4966) ** 2, 0.214, ">=")
    chk("5.5  R/N <= 1/30 (R = sqrt(N)/3, N >= 100)", R / N, mp.mpf(1) / 30)
    chk("5.5  2.15 e/(50.3*30) <= 0.0039", 2.15 * e / (50.3 * 30), 0.0039)
    chk("5.5  2.0137/50.3 <= 0.041", 2.0137 / 50.3, 0.041)
    chk("5.5  0.0039 + 0.041*2^-N <= 0.005", 0.0039 + 0.041 * mp.mpf(2) ** (-N), 0.005)
    chk("5.5  0.214N - 0.005 > 0", 0.214 * N - 0.005, 0, ">")
    # ---- 5.6 ----
    chk("5.6  e^{-1/N} >= 0.99", mp.e ** (-1 / N), 0.99, ">=")
    chk("5.6  e^{1/N} <= 1.0101", mp.e ** (1 / N), 1.0101)
    chk("5.6  e - 1 <= 1.7183", e - 1, 1.7183)
    chk("5.6  0.232 > erel", 0.232, erel, ">")
    chk("5.6  N/e - 2.15 R erel >= 0.3678N  [|f'| / R^{N-1}]", N / e - 2.15 * R * erel, 0.3678 * N, ">=")
    chk("5.6  1.0101(1.7183 + erel) <= 1.7358", 1.0101 * (1.7183 + erel), 1.7358)
    chk("5.6  1.7358/9 <= 0.1929", 1.7358 / mp.mpf(9), 0.1929)
    chk("5.6  0.3678 > 0.1929", 0.3678, 0.1929, ">")
    chk("5.6  1.0101^2 <= 1.0202  (as written: |z|^2 <= 1.0202 R^2)", mp.mpf(1.0101) ** 2, 1.0202)
    chk("5.6  e^{2/N} <= 1.0202  (true sup of |z|^2/R^2 on D_a)", mp.e ** (2 / N), 1.0202)
    chk("5.6  e^{2/N}/9 <= 0.1134  (what is needed: |z|^2 <= 0.1134N)", mp.e ** (2 / N) / 9, 0.1134)
    chk("5.6  1.0101*2.15 <= 2.18", 1.0101 * 2.15, 2.18)
    chk("5.6  0.232 - erel >= 0.2319", 0.232 - erel, 0.2319, ">=")
    chk("5.6  (2.18 + 1.585)/23.19 < 1  [|E| < 2^-N on the arc, R <= N]", (2.18 + 1.585) / 23.19, 1, "<")
    chk("5.6  0.415 - 0.1134 - 2^-N/N > 0.30", 0.415 - 0.1134 - mp.mpf(2) ** (-N) / N, 0.30, ">")
    # ---- 5.7 / 5.8 ----
    chk("5.7  0.7^2 + 0.5^2 < 1 (right side of T inside D_a)", mp.mpf(0.49) + 0.25, 1, "<")
    chk("5.7  x_L = -N log 2 - 1 < -sqrt(3)/2", -N * mp.log(2) - 1, -mp.sqrt(3) / 2, "<")
    chk("5.8  2/N < 2 pi/N (disjoint sectors)", 2 / N, 2 * mp.pi / N, "<")

section("Lemma 5.3 (Bernoulli), from the series")
z4 = 2 * mp.zeta(4) / (2 * mp.pi) ** 4 / (1 - (2 * mp.pi) ** (-2))
chk("5.3  tail sum_{k>=2} 2 zeta(2k)/(2pi)^{2k} <= 0.00143", z4, 0.00143)
chk("5.3  1 - 1/2 - 1/12 - 0.00143 >= 0.415", 1 - mp.mpf(1) / 2 - mp.mpf(1) / 12 - mp.mpf(0.00143), 0.415, ">=")
chk("5.3  1 + 1/2 + 1/12 + 0.00143 <= 1.585", 1 + mp.mpf(1) / 2 + mp.mpf(1) / 12 + mp.mpf(0.00143), 1.585)
chk("5.3  e^{-1}/1.585 >= 0.232", mp.e ** (-1) / 1.585, 0.232, ">=")
# direct evaluation of beta on a fine polar grid of |v| <= 1 (mp, 40 digits)
mp.mp.dps = 30
mn, mx, mnE = mp.inf, 0, mp.inf
for a in range(0, 201):
    r = mp.mpf(a) / 200
    for k in range(0, 720):
        v = r * mp.expjpi(mp.mpf(k) / 360)
        b = v / (1 - mp.e ** (-v)) if v != 0 else mp.mpf(1)
        mn = min(mn, mp.re(b))
        mx = max(mx, abs(b))
        if a == 200:
            mnE = min(mnE, abs(mp.e**v - 1))
print("  grid (201 radii x 720 angles): min Re beta = %s, max |beta| = %s, min_{|v|=1}|e^v-1| = %s" % (
    mp.nstr(mn, 8), mp.nstr(mx, 8), mp.nstr(mnE, 8)))

print("\nFAILED:", fails if fails else "none")
