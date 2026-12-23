# Curated by Paata Ivanisvili
# The numbers alpha_n, gamma_n, beta_n, sigma_n, delta_n, P_n of Theorem 2 in 400-digit interval arithmetic (mpmath.iv).
# Output: one line per round, n, 1000 c_n and outward rounded double end points (hexadecimal).   usage: constants.py d
import re, sys, math
from mpmath import iv, mp, mpf
iv.dps = 400
mp.dps = 420
d = int(sys.argv[1])
src = open("criterion.hpp").read()
c1000 = [int(a) for a in re.search(r"if \(d == %d\) return \{([0-9,]*)\}" % d, src).group(1).split(",")]
assert len(c1000) == 100
one, zero = iv.mpf(1), iv.mpf(0)
C = math.comb
def down(a):
    f = float(a)
    while mpf(f) > a: f = math.nextafter(f, -math.inf)
    return f
def up(a):
    f = float(a)
    while mpf(f) < a: f = math.nextafter(f, math.inf)
    return f
def geo(x, m):                      # 1 + x + ... + x^(m-1), so 1 - x^m = (1-x) geo(x,m)
    r = zero
    for k in range(m): r = r + x ** k
    return r
p = [zero] * (d + 1); p[d] = one; P = one
out = []; width = 0
for n, c in enumerate(c1000, 1):
    pi = [iv.mpf(min(1000, max(0, c - 1000 * i))) / 1000 for i in range(d + 1)]
    l = [p[i] / P for i in range(d + 1)]
    al = sum((l[i] * pi[i] for i in range(1, d + 1)), zero)
    ga = sum((l[i] * pi[i] * (1 - al) ** (i - 1) for i in range(1, d + 1)), zero)
    be = sum((l[i] * pi[i] * al * geo(1 - al, i - 1) for i in range(1, d + 1)), zero)           # = alpha - gamma
    si = sum((l[i] * (1 - pi[i]) * (1 - ga) ** (i - 1) for i in range(1, d + 1)), zero)
    de = sum((l[i] * (1 - pi[i]) * ga * geo(1 - ga, i - 1) for i in range(1, d + 1)), zero)     # = 1 - alpha - sigma
    assert abs((al - ga - be).mid) < mpf(10) ** -150 and abs((1 - al - si - de).mid) < mpf(10) ** -150
    p = [zero] + [sum((p[i] * (1 - pi[i]) * C(i - 1, k - 1) * si ** (k - 1) * (be + de) ** (i - k) for i in range(k, d + 1)), zero) for k in range(1, d + 1)]
    P = sum(p[1:], zero)
    row = [n, c]
    for q in (al, ga, be, si, de, P):
        a, b = mpf(q.a._mpi_[0]) if hasattr(q.a, "_mpi_") else mpf(q.a), mpf(q.b._mpi_[1]) if hasattr(q.b, "_mpi_") else mpf(q.b)
        width = max(width, b - a)
        row += [down(a).hex(), up(b).hex()]
        assert down(a) <= a <= b <= up(b)
    assert down(mpf(si.a._mpi_[0])) > 0
    out.append(" ".join(map(str, row)))
open("constants_%d.txt" % d, "w").write("\n".join(out) + "\n")
print("d=%d: written; largest width of the 400-digit intervals %s; sigma_n > 0 for all n" % (d, mp.nstr(width, 3)))
