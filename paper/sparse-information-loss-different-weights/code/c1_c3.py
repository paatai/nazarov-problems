# Curated by Paata Ivanisvili
# Appendix A of the paper: proof of (C1), (C3) with ball arithmetic (Arb, python-flint).
# D_n(z) of the paper is called R(n,v) here. The program also writes enclosures of the coefficients
# a^{(j)}_n for the proof of (C2) to the file coef_c2.txt in the current directory.
from flint import arb, arb_series, ctx, fmpq, arb_poly
import re, sys
ctx.prec = 400
NT = 320                      # number of Taylor coefficients
ctx.cap = NT + 1
TAB = """
1 0.03327 0.02109 0.01443 -0.00619
2 0.24205 -0.03136 0.05153 -0.01754
3 0.33632 0.19974 0.00558 -0.04503
4 0.60666 0.62720 -0.40306 -0.01614
5 0.96516 0.85972 -0.71888 0.03607
6 1.30220 0.64391 -0.56027 0.05412
7 1.54201 0.22605 -0.11153 0.02476
8 1.61308 0.07148 0.05734 0.08981
9 1.61601 0.06455 0.14500 0.09078
10 1.60566 0.11253 0.15577 0.08063
11 1.61875 0.14924 0.13774 0.06209
12 1.65371 0.16401 0.10515 0.04230
13 1.70404 0.15660 0.07014 0.02424
14 1.76119 0.13316 0.03986 0.01030
15 1.84063 0.08851 0.02298 0.00119
16 1.21893 0.28442 -0.01538 0.00099
17 1.14610 0.11419 0.00000 0.00840
18 1.83563 -0.86834 0.26433 -0.01205
19 1.32403 -0.36633 0.01546 0.01449
20 1.17554 -0.08053 -0.18018 0.03423
21 0.86873 0.26976 -0.36380 0.05316
22 0.87363 0.25616 -0.29018 0.01655
23 1.03400 0.07245 -0.17296 0.03023
24 1.22403 -0.14709 0.06289 -0.05783
"""
def q5(s):                    # exact rational of a decimal with 5 digits
    sg = -1 if s[0] == '-' else 1
    s = s.lstrip('-'); a, b = s.split('.'); assert len(b) == 5
    return fmpq(sg*(int(a)*10**5+int(b)), 10**5)
gam = {}
for line in TAB.strip().splitlines():
    t = line.split(); gam[int(t[0])] = [q5(x) for x in t[1:]]
assert sorted(gam) == list(range(1, 25))
def c(n, j):                  # exact rational c_{nj}, j = 1..4
    g = fmpq(9, 10)**n
    if n <= 24: return g*gam[n][j-1]
    return g if j == 1 else fmpq(0)
lam = [None, fmpq(1, 4), fmpq(1), fmpq(3), fmpq(9)]
# Taylor coefficients of Theta
y = arb_series([0, 1])
rt2 = arb(2).sqrt()
al = arb(7)/5; be = 2*rt2 - al*(1+rt2)
Pi = (5*y*y - 12*y + 8)/4
sP = Pi.sqrt()                # branch with value +sqrt(2) at 0
Si = (3 - 2*y + 2*sP).sqrt()  # branch with value 1+sqrt(2) at 0
assert (sP[0]-rt2).contains(0) and (Si[0]-1-rt2).contains(0)
Th = al*Si/(2*sP) + be*(2-3*y+2*sP)/(4*sP*Si)
th = arb(1); b = []
for n in range(NT+1):
    if n > 0: th = th*(2*n-1)/(2*n)      # theta_n = (1/2)_n/n!
    b.append(Th[n]/th)
if __name__ == "__main__":
    print("b_0..b_5:", [b[k].str(12) for k in range(6)])
    print("largest radius of b_n:", max(float(b[k].rad()) for k in range(NT+1)))
    # (C3) and what is used for larger n
    worst = 0
    for n in range(26, NT+1):
        r = n*abs(b[n-1]-b[n])*(arb(10)/9)**n
        assert r < arb(1)/2, n
        worst = max(worst, float(r.upper()))
    print("(C3) proved for 26 <= n <=", NT, "; max n|b_{n-1}-b_n|(10/9)^n <=", worst)
    # (C1)
    def R(n, v):              # ball enclosure of R_n on the ball v
        s1 = arb(0); s2 = arb(0); s0 = b[n-1]-b[n]
        for j in range(1, 5):
            l = arb(lam[j]); e = (-l*v).exp(); cc = arb(c(n, j)); cp = arb(c(n-1, j)) if n > 1 else arb(0)
            s1 += cc*l*e; s2 -= cc*l*l*e; s0 += (cp-cc)*(1-e)
        return 4*v*s2 + (2-v)*s1 + n*s0
    def dR(n, v):             # enclosure of the derivative
        s = arb(0)
        for j in range(1, 5):
            l = arb(lam[j]); e = (-l*v).exp(); cc = arb(c(n, j)); cp = arb(c(n-1, j)) if n > 1 else arb(0)
            # d/dv [4v p'' + (2-v)p' + n(p_{n-1}-p_n)] = 4p''+4vp'''-p'+(2-v)p''+n(p_{n-1}'-p_n')
            s += e*(-4*cc*l*l + 4*v*cc*l**3 - cc*l - (2-v)*cc*l*l + n*(cp-cc)*l)
        return s
    def ball(lo, hi):
        return (lo+hi)/2 + arb(0, (hi-lo)/2)
    VMAX = 200
    for n in range(1, 26):
        g = (arb(9)/10)**n; cells = 0; mn = None
        stack = [(float(k), float(k+1)) for k in range(VMAX)]
        while stack:
            lo, hi = stack.pop(); mid = (lo+hi)/2; h = (hi-lo)/2
            v = arb(mid, h)
            val = R(n, arb(mid)) + dR(n, v)*arb(0, h)      # mean value form
            if val > 0:
                cells += 1; low = float((val/g).lower()); mn = low if mn is None else min(mn, low)
            else:
                assert h > 1e-9, ("C1 fails?", n, lo, hi, val)
                stack += [(lo, mid), (mid, hi)]
        # v >= VMAX: R_n(v) = n(p_{n-1}-p_n)(infinity) + exponential terms
        lim = n*(b[n-1]-b[n]); tail = arb(0); V = arb(VMAX)
        for j in range(1, 5):
            l = arb(lam[j]); cc = arb(c(n, j)); cp = arb(c(n-1, j)) if n > 1 else arb(0)
            lim += n*(cp-cc)
            # |4v c l^2| + |(2-v) c l| + n|cp-cc| times e^{-lv}; decreasing in v for v >= 200 (l >= 1/4)
            tail += (4*V*abs(cc)*l*l + (2+V)*abs(cc)*l + n*abs(cp-cc))*(-l*V).exp()
        assert lim - tail > 0, ("C1 tail", n)
        print("n=%2d (C1) proved; cells %5d; lower bound of R_n/(9/10)^n from the cells %.6f; limit value %.4f" % (n, cells, mn, float((lim/g).mid())))
    # output of coefficient enclosures for (C2): a^{(0)}_n = b_n+sum_j c_{nj}, a^{(j)}_n = -c_{nj}
    import struct
    def enc(x):               # outward rounded doubles
        import math
        lo = float(x.lower()); hi = float(x.upper())
        return math.nextafter(lo, -math.inf), math.nextafter(hi, math.inf)
    with open("coef_c2.txt", "w") as f:
        N0 = 240
        f.write("%d\n" % N0)
        for n in range(N0+1):
            row = []
            a0 = b[n] + (sum((arb(c(n, j)) for j in range(1, 5)), arb(0)) if n else arb(0))
            row += list(enc(a0))
            for j in range(1, 5):
                row += list(enc(-arb(c(n, j)) if n else arb(0)))
            f.write(" ".join(x.hex() for x in row)+"\n")
    print("coefficients written, N0 =", N0)
