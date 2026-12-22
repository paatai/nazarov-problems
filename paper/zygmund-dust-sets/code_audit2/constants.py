# Curated by Paata Ivanisvili
# Every numerical inequality of Sections 4 to 6 of main.tex (md5 94af66c5...), recomputed from the table (4.1) in exact fractions.
from fractions import Fraction as F
T = {"a": dict(Q=2, M=2**10, m0=10, g=F(5, 2), l=F(25, 24), w=F(1, 1000), e=F(1, 1000), al=F(13, 3), rho=F(1, 10**7)),
     "b": dict(Q=8, M=8, m0=1, g=F(5, 2), l=F(25, 24), w=F(19, 16), e=F(5, 16), al=F(13, 12), rho=F(1, 64)),
     "c": dict(Q=256, M=256, m0=1, g=F(4), l=F(21, 10), w=F(7), e=F(1, 30), al=F(13, 384), rho=F(1, 2))}
th = F(1, 10**7); bad = []; n = 0
def ck(case, name, ok):
    global n
    n += 1
    if not ok: bad.append((case, name))
for c, t in T.items():
    Q, M, m0, g, l, w, e, al, rho = (t[k] for k in ("Q", "M", "m0", "g", "l", "w", "e", "al", "rho"))
    k = 1 + 2 * g / Q
    ck(c, "M = Q^m0, alpha = 26/(3Q)", M == Q**m0 and al == F(26, 3 * Q))
    ck(c, "P3 heavy (a) / light", 6 * M * (rho if c == "a" else th / 10) <= F(1, 1000) and 6 * M * th / 10 <= F(1, 1000) and w >= F(1, 1000))
    sh = m0 * rho                                                   # largest sigma of a heavy block
    ck(c, "P4", F(8, 3) * al * max(sh, th / 10) <= F(1, 20))
    ck(c, "(4.4)", k <= F(7, 2))
    # Lemma 4.1 (ii), h = 0 ; heavy and light
    for s, lam in ((sh, l), (th / 10, F(25, 24))): ck(c, "4.1 h=0", 1 / (1 - s) <= lam and 2 / (1 - s) <= g)
    # h >= 1
    for s, lam in ((sh, l), (th / 10, F(25, 24))): ck(c, "4.1 mu", 1 / (1 - k * s) <= lam)
    hv = (1 + 2 * m0) * g / M + (F(2) if c == "a" else 1)
    ck(c, "4.1 N heavy", hv * l <= g and hv <= (F(21, 20) if c == "c" else F(21, 10)))
    for m in range(1, 200):
        big = max(M**2, Q**(m - 1))
        ck(c, "4.1 N light", (1 + 2 * m) * g / (Q * big) <= F(1, 10)); ck(c, "4.2 light", F(1 + 8 * m, Q * big) <= F(1, 2))
        ck(c, "5.1 light m <= max", m <= big)
    ck(c, "4.1 N light total", F(21, 10) * F(25, 24) <= g)
    # clusters
    if c != "a": ck(c, "omega", w == 12 * rho + 1); ck(c, "not joined with two", rho + F(2, 6) < 1)
    # Lemma 4.2
    ck(c, "4.2 (i)", (1 + w) / (M - 1) <= e)
    ck(c, "4.2 (ii) sigma", F(4, 6) + 8 == F(26, 3)); ck(c, "4.2 light r", F(4, 3) / (M * Q) <= F(1, 12)); ck(c, "4.2 light sum", F(1, 12) + F(1, 2) <= F(5, 8))
    if c == "a": ck(c, "4.2 heavy (a)", 1 + 8 * m0 + F(4, 3) <= F(5, 8) * M)
    else: ck(c, "4.2 heavy (b),(c)", F(8, M) <= al and F(5, M) <= F(5, 8))
    d = (1 + w) * F(M, M - 1) / 6
    ck(c, "4.2 (iii)", d <= (F(27, 20) if c == "c" else F(5, 12)) and d / M <= F(5, 12))
    # Lemma 5.1
    ck(c, "5.1 (i)", g / 20 <= F(1, 5)); ck(c, "5.1 (ii)", F(3, 5) + e < 1); u = 2 * e + F(1, 10**4)
    ck(c, "5.1 (iii) Y0", l / 6 * u <= F(1, 9)); ck(c, "5.1 (iii) later", g * l / (6 * Q) * u <= F(1, 9)); ck(c, "5.1 (iii) heavy", g / 6 * u <= F(4, 15))
    ck(c, "5.1 (iii) light", F(7, 2) * F(25, 24) <= 5 and g <= 5 and 5 * th <= F(4, 15))
    print("case", c, "exceptional part in 5.1 (iii):", float(max(l / 6 * u, g * l / (6 * Q) * u) + g / 6 * u), "< 0.4")
    # Lemma 5.2
    ck(c, "5.2 W", w + F(6, 5) <= 10 and w + F(6, 5) < 12); ck(c, "5.2 light", e + F(1, 10**4) < F(3, 5)); ck(c, "5.2 heavy", e <= F(1, 2))
    # Section 5.3 and Section 6
    ck(c, "8 rho", F(7, 2) * l <= 8)
    if c != "a":
        r = rho; ck(c, "(6.1) j=1", 2 / (1 - r) <= g); q = 1 - r * k; ck(c, "(6.1) mu", q >= (F(24, 25) if c == "b" else F(31, 64)))
        ck(c, "(6.1) N", (1 + 3 * g / Q) <= (2 if c == "b" else F(21, 20)) and (1 + 3 * g / Q) / q <= g); ck(c, "6 cells", 1 - 2 * g / Q >= F(1, 4))
ck("-", "1/9 + 4/15 < 2/5", F(1, 9) + F(4, 15) < F(2, 5)); ck("-", "chain in (a)", 21 * (F(3, 1000) + F(1, 10**4)) <= F(1, 10) and 1 + 2 * 10 == 21)
ck("-", "4.2 (iii) (c), 1 or 2 cells", F(1, 4) - F(2, 180) >= F(1, 5) and F(1, 30) / 6 == F(1, 180)); ck("-", "1-0.9", 1 - 2 * F(27, 20) / 3 >= F(1, 10))
print(n, "inequalities checked; failures:", bad)
