"""Ball-arithmetic (Arb via python-flint) check of the numerical constants used in Section 6 of the
paper (the wheel, Proposition 6.3; the square and hexagonal tilings, Propositions 6.5 and 6.6).  Every printed
inequality is certified for all points of the balls (Arb comparisons are rigorous).  Run: python3 constants.py
"""
from flint import arb, ctx

ctx.prec = 200
pi = arb.pi()
ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and cond


# ---- square lattice, tau = i, q = e^{-pi}, c_n = q^{2n}/(1-q^{2n}) > 0 ----
q = (-pi).exp()
r = q                                   # q^{2n} cosh(n pi) <= e^{-n pi} = r^n
tail = 4 * (r**2 * (2 - r) / (1 - r) ** 2) / (1 - q**4)   # >= 4 sum_{n>=2} n c_n cosh(n pi)
lead = 1 / (pi.cosh() + 1)                                 # <= 1/(cosh 2b - cos 2a) for |b| <= pi/2
print("square: 1/(cosh pi+1) =", lead, " tail bound =", tail)
check("square: 1/(cosh pi + 1) - 4 sum_{n>=2} n c_n cosh(n pi) > 0", lead - tail > 0)
# n c_n is decreasing (n c_n / ((n+1) c_{n+1}) >= (n/(n+1)) e^{2 pi} (1-q^{2n+2})/(1-q^{2n})... > 1),
# so the alternating sum c_1 - 2c_2 + 3c_3 - ... is >= 0 and w(e) = 1 - pi - 8 pi (alt sum) <= 1 - pi.
check("square: (n/(n+1)) e^{2pi} (1 - q^4) > 1 (n c_n decreasing)", arb(1) / 2 * (2 * pi).exp() * (1 - q**4) > 1)
check("square: w(e) <= 1 - pi < -1 (saddle at edge midpoint)", 1 - pi < -1)

# ---- hexagonal lattice, tau = e^{i pi/3}, q^2 = -p, p = e^{-pi sqrt3} ----
s3 = arb(3).sqrt()
p = (-pi * s3).exp()
b0 = pi / (2 * s3)                       # = kappa * l/(2 sqrt3), height of the deep hole
kap2 = pi * s3 / 2                       # kappa^2 = pi Im tau
ch = (2 * b0).cosh()
rr = p * (2 * b0).exp()                  # p^n cosh(2 n b0) <= rr^n
tailh = 4 * (rr**2 * (2 - rr) / (1 - rr) ** 2) / (1 - p**2)
leadh = 1 / (ch + 1) - 4 * p * ch        # |c_1| <= p
print("hex: 1/(cosh(2b0)+1) - 4p cosh(2b0) =", leadh, " tail bound =", tailh)
check("hex: bracket lower bound > 0", leadh - tailh > 0)
# d_n = (-1)^n c_n = p^n/(1-(-p)^n) lies in (0, p^n/(1-p)], so sum n d_n <= p/(1-p)^3
S_up = p / (1 - p) ** 3
print("hex: sum n d_n <=", S_up)
check("hex: kappa^2 (1 - 8 sum n d_n) > 2  (|w(e)| > 1)", kap2 * (1 - 8 * S_up) > 2)

# ---- wheel z^N - 1: (N/2) log N - (N+1)/2 > 0 for N >= 4 (increasing in N) ----
for N in [4, 5, 6]:
    val = arb(N) / 2 * arb(N).log() - arb(N + 1) / 2
    check("wheel: (N/2)log N - (N+1)/2 > 0 at N=%d" % N, val > 0)
# derivative of (N/2)log N - (N+1)/2 in N is (log N + 1)/2 - 1/2 = (log N)/2 > 0
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
