"""Plot data for the (a, b) square, a, b in (0, 1/2): boundaries of the mysterious region and known points.

Region R = {d_a + d_b > 1, tau_a tau_b < 1};  d = log 2 / log(1/a),  tau = a / (1 - 2a).
  dimension curve  d_a + d_b = 1   :  b = 2^(-1/(1 - d_a))            (defined for a > 1/4... d_a > 0)
  thickness curve  tau_a tau_b = 1 :  b = (1 - 2a) / (2 - 3a)
usage: python region.py > region_table.txt
"""
import math


def d(x):
    return math.log(2) / math.log(1 / x)


def tau(x):
    return x / (1 - 2 * x)


print("# a   b_dim(a) [d_a+d_b=1]   b_thick(a) [tau_a tau_b=1]   (R at fixed a: b_dim < b < b_thick)")
for k in range(1, 50):
    a = k / 100
    bt = (1 - 2 * a) / (2 - 3 * a)
    da = d(a)
    bd = 2 ** (-1 / (1 - da)) if da < 1 else float("nan")
    print("%.2f  %.6f  %.6f%s" % (a, bd, bt, "" if bd < bt else "   (R empty at this a)"))

g = 1.0321
pts = [
    ("test pair (1/4,1/3) [open]", 1 / 4, 1 / 3),
    ("Pourbarat CCM 2015 resonant pair gamma^-40, gamma^-31 (stable intersection)", g ** -40, g ** -31),
    ("this work: (1413/5000, 751/2000) certified interval", 1413 / 5000, 751 / 2000),
    ("this work: (283/1000, 3/8) certified interval", 283 / 1000, 3 / 8),
    ("MO Thm D example: (l^2, l), l = sqrt2 - 1 (theta = 2, sum = [0,2])", (math.sqrt(2) - 1) ** 2, math.sqrt(2) - 1),
    ("(141/500, 47/125) [search failed]", 141 / 500, 47 / 125),
    ("(71/250, 187/500) [search failed]", 71 / 250, 187 / 500),
    ("(7/25, 189/500) [search failed]", 7 / 25, 189 / 500),
    ("(29/100, 37/100) [search failed]", 29 / 100, 37 / 100),
    ("(57/200, 3/8) [search failed]", 57 / 200, 3 / 8),
    ("near-thick (0.3, 0.36) [search failed]", 0.3, 0.36),
    ("(0.28, 0.37) [search failed]", 0.28, 0.37),
]
print("\n# point                                            a         b        d_a+d_b   tau_a*tau_b  log b/log a")
for name, a, b in pts:
    print("%-75s %.6f %.6f %.5f %.5f %.6f" % (name, a, b, d(a) + d(b), tau(a) * tau(b), math.log(b) / math.log(a)))

print("\n# resonant measure-zero arcs (Solomyak 1997 Rem. 2; Peres-Shmerkin 2009): b = a^(p/q) with")
print("# 2^(p+q) - 1 < a^(-p) < 2^(p+q)  (then dim(C_a + C_b) <= log(2^(p+q)-1)/log(a^-p) < 1 although d_a + d_b > 1)")
for (p, q) in [(1, 1), (2, 1), (3, 2), (4, 3), (31, 40)]:
    lo = (2 ** (p + q)) ** (-1 / p)
    hi = (2 ** (p + q) - 1) ** (-1 / p)
    print("  p/q = %d/%d : a in (%.6f, %.6f), b = a^(%d/%d) in (%.6f, %.6f)" % (p, q, lo, hi, p, q, lo ** (p / q), hi ** (p / q)))
