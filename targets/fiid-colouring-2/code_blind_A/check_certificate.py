# Curated by Paata Ivanisvili
# Second check of the certificate written by verify.cpp, with a separate implementation:
#  - constants with 1500 bits, evaluation with 200 bits (about 60 digits), all formulas copied literally from the statement of Theorem 2;
#  - derivatives by central difference quotients with step 1e-20 (error far below 1e-15);
#  - thresholds are read from the statements file, not from the C++ code.
# Not an interval computation: rounding errors (about 1e-55) are ignored; the inequalities hold with margins >= 1e-11.
# usage: check_certificate.py d q certificate_file [every k-th cell]
import math, re, sys
try:
    import gmpy2
    from gmpy2 import mpfr
    def setprec(b): gmpy2.get_context().precision = b
except ImportError:
    from mpmath import mp, mpf as mpfr
    def setprec(b): mp.prec = b
C = math.comb
d, q, path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
step = int(sys.argv[4]) if len(sys.argv) > 4 else 1
text = open("../blind_statements_A.md").read()
c1000 = [int(a) for a in re.search(r"\nd=%d:\n([0-9 ]+)" % d, text).group(1).split()]
J = len(c1000); assert J == 100
setprec(1500)
one, zero = mpfr(1), mpfr(0)
pi = [None] + [[min(one, max(zero, mpfr(c) / 1000 - i)) for i in range(d + 1)] for c in c1000]
p = [zero] * (d + 1); p[d] = one
al, ga, be, si, de, P = ([None] * (J + 1) for _ in range(6)); P[0] = one
for n in range(1, J + 1):
    l = [a / P[n-1] for a in p]; R = range(1, d + 1)
    al[n] = sum((l[i] * pi[n][i] for i in R), zero)
    ga[n] = sum((l[i] * pi[n][i] * (1 - al[n]) ** (i-1) for i in R), zero)
    be[n] = al[n] - ga[n]
    si[n] = sum((l[i] * (1 - pi[n][i]) * (1 - ga[n]) ** (i-1) for i in R), zero)
    de[n] = 1 - al[n] - si[n]
    p = [zero] + [sum((p[i] * (1 - pi[n][i]) * C(i-1, k-1) * si[n] ** (k-1) * (be[n] + de[n]) ** (i-k) for i in range(k, d + 1)), zero) for k in R]
    P[n] = sum(p, zero); assert si[n] > 0
setprec(200)
al, ga, be, si, de = [[None] + [+a for a in v[1:]] for v in (al, ga, be, si, de)]
pi = [None] + [[+a for a in row] for row in pi[1:]]
def powers(x, m):
    r = [mpfr(1)]
    for _ in range(m): r.append(r[-1] * x)
    return r
def H(y, phi):                       # y: list in the order a_1,b_1,c_1,d_1,a_2,...,L
    W = [[zero] * (d + 1) for _ in range(J + 1)]; W[0][d] = mpfr(1); aux = [None] * (J + 1)
    for n in range(1, J + 1):
        ya, yb, yc, yd = y[4*n-4:4*n]
        e = de[n] * ya + be[n] * yb; h = 1 - phi[n] + phi[n] * yd
        s = si[n] * h + e; m = si[n] * h + de[n] * ya; z = al[n] * yc
        aux[n] = (powers(e, d), powers(si[n], d), powers(s, d), powers(s + ga[n], d), powers(m, d), powers(m + z, d))
        pe, ps = aux[n][0], aux[n][1]
        for k in range(1, d + 1):
            W[n][k] = sum((W[n-1][i] * (1 - pi[n][i]) * C(i-1, k-1) * ps[k-1] * pe[i-k] for i in range(k, d + 1)), zero)
    yl = powers(y[4*J], d); B = [None] * (J + 1); B[J] = yl
    for n in range(J, 0, -1):
        pe, ps, s_, sg, m_, mz = aux[n]
        B[n-1] = [pi[n][i] * (mz[i] - m_[i]) + (1 - pi[n][i]) * (sg[i] - s_[i] + sum((C(i, k) * ps[k] * pe[i-k] * B[n][k] for k in range(i + 1)), zero)) for i in range(d + 1)]
    out = []
    for n in range(1, J + 1):
        pe, ps, s_, sg, m_, mz = aux[n]; w = W[n-1]; R = range(1, d + 1)
        out += [sum((w[i] * (1 - pi[n][i]) * (sg[i-1] - s_[i-1]) for i in R), zero), sum((w[i] * pi[n][i] * (mz[i-1] - m_[i-1]) for i in R), zero),
                sum((w[i] * pi[n][i] * mz[i-1] for i in R), zero), sum((W[n][i] * B[n][i-1] for i in R), zero)]
    return out + [sum((W[J][i] * yl[i-1] for i in range(1, d + 1)), zero)]
K = 4 * J + 1
H1 = H([mpfr(1)] * K, [one] * (J + 1))
phi = [one] + [H1[4*n-1] / P[n] for n in range(1, J + 1)]
on = [k for k in range(K) if abs(H1[k]) > mpfr(10) ** -40]
print("d=%d q=%d: removed classes %d, smallest H_kappa(1) of the others %.3e" % (d, q, K - len(on), float(min(H1[k] for k in on))))
def ypoint(x, om, j, v=None, h=0): return [om ** 3 * (1 - mpfr(j) / q * (1 - x[k]) ) + (h * mpfr(j) / q * v[k] if v else 0) for k in range(K)]
def G(x, om):
    g = [zero] * K
    for j in range(2, q + 1):
        a = H(ypoint(x, om, j), phi)
        for k in on: g[k] += om * (-1) ** j * (j-1) * C(q, j) * a[k] / H1[k]
    return g
def upper_DG(lo, hi, om_lo, om_hi, v):   # Phi has coefficients >= 0: its derivatives increase, so take hi for even j and lo for odd j
    h = mpfr(10) ** -20; g = [zero] * K
    for j in range(2, q + 1):
        x, om = (hi, om_hi) if j % 2 == 0 else (lo, om_lo)
        a, b = H(ypoint(x, om, j, v, h), phi), H(ypoint(x, om, j, v, -h), phi)
        for k in on: g[k] += (-1) ** j * (j-1) * C(q, j) * (a[k] - b[k]) / (2 * h) / H1[k]
    return [om_hi ** 4 * max(a, zero) for a in g]
f = open(path); cells = done = 0; end = 0.0; worst = 0; slack = 1; prev = None
while True:
    line = f.readline()
    if not line: break
    t0, t1 = [float.fromhex(a) for a in line.split()]
    lo, hi, hi1, v = [[mpfr(float.fromhex(a)) for a in f.readline().split()] for _ in range(4)]
    assert t0 == end and t1 > t0 and all(a >= 1 for a in v)                           # the cells cover [0,1) without gaps
    assert all(a == 1 for a in hi) if prev is None else all(hi[k] == prev[k] for k in range(K))   # hi_0 = 1, and hi is handed over
    end, prev = t1, hi1; cells += 1
    if (cells - 1) % step and t1 < 1: continue
    done += 1; o0, o1 = 1 - mpfr(t0), 1 - mpfr(t1)
    r = max(a / b for a, b in zip(upper_DG(lo, hi, o1, o0, v), v)); worst = max(worst, r); assert r < 1
    if t1 < 1:
        g, u = G(lo, o1), G(hi1, o1)
        for k in on:
            assert lo[k] <= hi1[k] <= hi[k] and max(g[k], 0) >= lo[k] and min(u[k], 1) <= hi1[k]
            if lo[k] > 0: slack = min(slack, g[k] - lo[k])
            if hi1[k] < min(1, hi[k]): slack = min(slack, hi1[k] - u[k])
    else: assert all(a == 0 for a in lo)
assert end == 1.0
print("cells: %d, covering [0,1); checked: %d; largest ratio (DG v)/v: %.6f; smallest slack in (1),(2): %.3e; ALL INEQUALITIES HOLD" % (cells, done, float(worst), float(slack)))
