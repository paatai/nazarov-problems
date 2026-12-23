# Curated by Paata Ivanisvili
"""Check of the formulas in the section "Our progress" of the sheet N188 (steps 1-5 of the proof and the remarks).
Exact integer or rational arithmetic where the text states an inequality; mpmath (40 digits) for the constants of (3).
Run: nice -n 10 python3 check_sheet_proof.py > check_sheet_proof.out"""
import itertools
import math
from collections import Counter
from fractions import Fraction as F
from mpmath import mp, mpf, log, sqrt, findroot, taylor

mp.dps = 40
OK = {True: "ok", False: "FAILED"}


def zeros(order):
    """number of i in {0,...,n-1} with equally many letters of both ratios among the first i letters"""
    s = L = 0
    for a in order:
        L += s == 0
        s += 1 if a == 16 else -1
    return L


def Z(n, rho):
    """E[rho^L; S_n = 0] for the simple random walk, exact if rho is a Fraction"""
    st = {0: F(1) if isinstance(rho, F) else mpf(1)}
    half = F(1, 2) if isinstance(rho, F) else mpf(1) / 2
    for _ in range(n):
        new = {}
        for h, w in st.items():
            w = w * rho if h == 0 else w
            for d in (1, -1):
                new[h + d] = new.get(h + d, 0) + w * half
        st = new
    return st.get(0, 0)


print("== (1), q = 2 (integers only)")
a = F(216, 100)   # upper bound of 3^0.7
b = F(264, 100)   # upper bound of 4^0.7
print(" 3^0.7 < 2.16, 4^0.7 < 2.64:", OK[3 ** 7 < a ** 10 and 4 ** 7 < b ** 10])
lhs = 2 * F(19, 40) ** 2 * a + F(1, 20) ** 2 * b
print(" 2(19/40)^2 3^0.7 + (1/20)^2 4^0.7 <", float(lhs), "< 1, so D(mu) > 0.7:", OK[lhs < 1])
print(" log2/log3 > 0.63:", OK[2 ** 100 > 3 ** 63])
print(" sum of squares (19/20)^2 * 3/8 = 1083/3200:", OK[F(19, 20) ** 2 * F(3, 8) == F(1083, 3200)])
print(" log(3200/1083)/log3 < 0.987:", OK[3200 ** 1000 < 3 ** 987 * 1083 ** 1000])

print("== (2)")
d = log(2) / log(3)
eps = mpf(100) ** (-d)
print(" 100^(-log2/log3) = %s < 0.055 < 0.057 < 1-sqrt(8/9) = %s: %s" % (
    mp.nstr(eps, 8), mp.nstr(1 - sqrt(mpf(8) / 9), 8), OK[eps < 0.055 and 0.057 < 1 - sqrt(mpf(8) / 9)]))
print(" (1-0.055)^2 > 8/9 (exact):", OK[F(945, 1000) ** 2 > F(8, 9)])

print("== (1), general q: bound (B) at weight eps of the third map, and D_q(mu)+D_q(mu')")
for q in (1.01, 1.1, 1.5, 2, 3, 5, 10, 50):
    q = mpf(q)
    found = None
    for k in range(1, 200):
        e = mpf(2) ** (-k)
        bound = (q * log(1 / (1 - e)) - log(2 * mpf(4) ** (-q) + mpf(2) ** (-q))) / ((q - 1) * log(3))
        f = lambda t: 2 * ((1 - e) / 2) ** q * mpf(3) ** t + e ** q * mpf(4) ** t - 1
        lo, hi = mpf(0), q
        for _ in range(140):
            mid = (lo + hi) / 2
            if f(mid) < 0:
                lo = mid
            else:
                hi = mid
        Dq = lo / (q - 1)
        if bound < 1 < Dq + d:
            found = (k, bound, Dq + d)
            break
    print("  q=%-5s eps=2^-%d: bound %s < 1 < %s" % (mp.nstr(q, 4), found[0], mp.nstr(found[1], 6), mp.nstr(found[2], 6)))

print("== (3): constants")
s = findroot(lambda x: 2 * mpf(16) ** (-x) + 2 * mpf(36) ** (-x) - 1, 0.44)
sp = log(2) / log(24)
delta = 2 * mpf(16) ** (-s) - 2 * mpf(36) ** (-s)
print(" s=%s s'=%s delta=%s s+s'=%s" % tuple(mp.nstr(x, 12) for x in (s, sp, delta, s + sp)))
print(" (4*24^-s)^2 = 1-delta^2:", OK[abs((4 * mpf(24) ** (-s)) ** 2 - (1 - delta ** 2)) < mpf(10) ** (-30)])
bd = s + sp - log(9 * (1 - delta ** 2) / 8) / (2 * log(24))
print(" bound s+s'-log(9(1-delta^2)/8)/(2 log 24) = %s (< 0.6458: %s)" % (mp.nstr(bd, 12), OK[bd < 0.6458]))

print("== (3), Step 4: all pairs (w,v), exact rational positions")
maps1 = [(16, F(0)), (16, F(1, 2)), (36, F(1, 4)), (36, F(3, 4))]
for n in (2, 4, 6):
    pos_v = []
    for e in itertools.product((0, 1), repeat=n):
        pos_v.append(sum(F(x, 2) / 24 ** i for i, x in enumerate(e)))
    den = 4 * 16 ** n * 36 ** n * 24 ** n
    pv = [int(x * den) for x in pos_v]
    total = 0          # number of coincident pairs within one order of the ratios
    predicted = 0      # sum over the orders of 6^L 4^(n-L)
    allcount = Counter()
    good = True
    for order in itertools.product((16, 36), repeat=n):
        if order.count(16) * 2 != n:
            continue
        opts = [[m for m in maps1 if m[0] == a] for a in order]
        c = Counter()
        for w in itertools.product(*opts):
            lam, x = F(1), F(0)
            for (r, t) in w:
                x += lam * t
                lam /= r
            assert lam == F(1, 24 ** n)
            x = int(x * den)
            for y in pv:
                c[x + y] += 1
        allcount.update(c)
        N = sum(m * m for m in c.values())
        L = zeros(order)
        good &= N >= 6 ** L * 4 ** (n - L)
        total += N
        predicted += 6 ** L * 4 ** (n - L)
    Zn = Z(n, F(3, 2))
    ident = predicted == 4 ** n * 2 ** n * Zn
    allN = sum(m * m for m in allcount.values())
    # bound of Step 2 with the merged weights of the text, and with the true multiplicities
    w2 = (mpf(24) ** (-s * n) * mpf(2) ** (-n)) ** 2
    b_text = -log(predicted * w2) / (n * log(24))
    b_formula = s + sp - log((1 - delta ** 2) ** (mpf(n) / 2) * mpf(Zn.numerator) / Zn.denominator) / (n * log(24))
    b_true = -log(allN * w2) / (n * log(24))
    print(" n=%d: squares counted in the text %d, true number %d (all orders together %d); lower bound holds for every order: %s; "
          "= 8^n Z_n: %s; bound from the text %s = formula: %s; bound from the true numbers %s"
          % (n, predicted, total, allN, OK[good], OK[ident], mp.nstr(b_text, 8), OK[abs(b_text - b_formula) < 1e-25], mp.nstr(b_true, 8)))

print("== generating function: coefficients of 2/(3 sqrt(1-t)-1) against Z_{2k}; growth 9/8")
co = taylor(lambda t: 2 / (3 * sqrt(1 - t) - 1), 0, 12)
print(" k=0..12 agree:", OK[all(abs(co[k] - mpf(Z(2 * k, F(3, 2)).numerator) / Z(2 * k, F(3, 2)).denominator) < 1e-15 for k in range(13))])
z = [Z(2 * k, mpf(3) / 2) for k in (100, 101, 200, 201)]
print(" Z_202/Z_200 = %s, Z_402/Z_400 = %s" % (mp.nstr(z[1] / z[0], 10), mp.nstr(z[3] / z[2], 10)))
for n in (6, 8, 20, 50, 200, 400):
    Zn = Z(n, mpf(3) / 2)
    print("  bound with words of length n=%d: %s" % (n, mp.nstr(s + sp - log((1 - delta ** 2) ** (mpf(n) / 2) * Zn) / (n * log(24)), 8)))

print("== (3), other q: weights with p_i^q lambda_i^(-tau) = 1/4")
for q in (1.2, 1.5, 2, 3, 6):
    q = mpf(q)
    tau = findroot(lambda t: 2 * mpf(4) ** (-1 / q) * (mpf(16) ** (-t / q) + mpf(36) ** (-t / q)) - 1, (q - 1) * 0.43)
    p16, p36 = mpf(4) ** (-1 / q) * mpf(16) ** (-tau / q), mpf(4) ** (-1 / q) * mpf(36) ** (-tau / q)
    Dq = tau / (q - 1)
    rho = (2 + mpf(2) ** q) / 4
    good = True
    for n in (2, 4):
        tot = mpf(0)
        for order in itertools.product((16, 36), repeat=n):
            if order.count(16) * 2 != n:
                continue
            L = zeros(order)
            pw = p16 ** (n // 2) * p36 ** (n // 2) * mpf(2) ** (-n)
            tot += pw ** q * (2 + mpf(2) ** q) ** L * mpf(4) ** (n - L)
        good &= abs(tot / (mpf(24) ** (-n * (q - 1) * (Dq + sp)) * Z(n, rho)) - 1) < 1e-25
    n = 2
    while Z(n, rho) <= 1:
        n += 2
        if n > 6000:
            break
    print("  q=%s: 2p16+2p36=1 %s; D_q(mu)=%s <= s: %s; formula for the sum of q-th powers: %s; Z_n^(q) > 1 first for n=%d; 1-(1-1/rho)^2 = %s < 1"
          % (mp.nstr(q, 3), OK[abs(2 * p16 + 2 * p36 - 1) < 1e-30], mp.nstr(Dq, 7), OK[Dq <= s], OK[good], n, mp.nstr(1 - (1 - 1 / rho) ** 2, 6)))

print("== planar remark: words of length 4 with two letters of each kind, projection orthogonal to (lam R - 1)t")
lam, g, t = 0.25, 1.0, complex(1.0, 0.3)
rot = complex(math.cos(g), math.sin(g))
f = {1: (lam * rot, 0j), 2: (lam * rot.conjugate(), t)}
v = (lam * rot - 1) * t
e = v * 1j / abs(v)
img = []
for w in itertools.product((1, 2), repeat=4):
    if w.count(1) != 2:
        continue
    A, B = 1 + 0j, 0j
    for a in w:
        B += A * f[a][1]
        A *= f[a][0]
    img.append((w, A, (B * e.conjugate()).real))
print(" linear part lam^4 without rotation:", OK[all(abs(A - lam ** 4) < 1e-15 for _, A, _ in img)])
cnt = Counter(round(x, 12) for _, _, x in img)
print(" multiplicities of the six projected images:", sorted(cnt.values(), reverse=True))
print(" (4^2+1+1)/16^2 = 9/128 and 128/9 < 16:", OK[F(18, 256) == F(9, 128) and F(128, 9) < 16])
