"""Paper audit 2: |G'| for s = 7, 11 with the independent geometry; Laczkovich's number for (x,y) = (-25,18);
squarefree parts from small (x,y); a rational point on the twist 11 y^2 = x(x-1)(x+3) or -11 y^2 = ... (consistency)."""
import sys
from math import isqrt
from fractions import Fraction
sys.dont_write_bytecode = True
import indep_enum as IE

for s, mode in ((7, "bary"), (7, "unit"), (11, "bary"), (11, "unit")):
    if mode == "unit" or s == 7:
        n = 1
        I = IE.Instance(s, n, mode)
        print("|G'| %s s=%d: %d" % (mode, s, len(I.G)))

def lac(x, y):
    return abs(x * y * (x + 2 * y) * (y + 2 * x))

def sqfree(m):
    f, d = 1, 2
    while d * d <= m:
        while m % (d * d) == 0:
            m //= d * d
        if m % d == 0:
            f *= d
            m //= d
        d += 1
    return f * m

x, y = -25, 18
v = lac(x, y)
print("(x,y)=(-25,18): x+2y=%d y+2x=%d |xy(x+2y)(y+2x)|=%d = 11*120^2? %s; sqfree part %d" % (x + 2 * y, y + 2 * x, v, v == 11 * 120 ** 2, sqfree(v)))
best = {}
for X in range(-60, 61):
    for Y in range(-60, 61):
        if X == 0 or Y == 0 or X + 2 * Y == 0 or Y + 2 * X == 0:
            continue
        q = sqfree(lac(X, Y))
        if q in (11, 13, 17, 7, 19) and (q not in best or max(abs(X), abs(Y)) < max(abs(best[q][0]), abs(best[q][1]))):
            best[q] = (X, Y, lac(X, Y))
print("smallest (x,y) with |x|,|y| <= 60 giving squarefree part 7, 11, 13, 17, 19:", best)
# rational points on d*y^2 = x(x-1)(x+3), x = p/q: need d*p*(p-q)*(p+3q)*q to be a perfect square
for d in (11, -11):
    found = None
    for q in range(1, 400):
        for p in range(-1200, 1200):
            if p == 0 or p == q or p == -3 * q:
                continue
            from math import gcd
            if gcd(p, q) != 1:
                continue
            t = d * p * (p - q) * (p + 3 * q) * q
            if t > 0 and isqrt(t) ** 2 == t:
                found = (p, q)
                break
        if found:
            break
    print("d=%d: rational point with x = %s" % (d, "%d/%d" % found if found else "none with q<400, |p|<1200"))
