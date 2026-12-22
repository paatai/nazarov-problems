# Curated by Paata Ivanisvili
# Second verification of the hypotheses of Lemma 5.1, written separately from phase1.py and certificate.cpp.
#   usage: OPENBLAS_NUM_THREADS=1 python3 second_check.py d q thresholds_file grid_file      (needs numpy and mpmath)
# Differences: the numbers of the first phase are enclosed with the interval arithmetic of mpmath (600 binary digits); all
# time intervals of the grid are treated at the same time with numpy arrays; condition (a) is checked with the upper bounds
# hat x_k (and hat x_0 = 1) in place of bar x_k, which is a stronger condition, because bar x_k <= hat x_k.
# Only the grid is taken from certificate.cpp.
import sys, time
from math import comb
import numpy as np
from mpmath import iv, mpf

d, q = int(sys.argv[1]), int(sys.argv[2])
read = lambda name, typ: [typ(x) for line in open(name) if line[0] != "#" for x in line.split()]
theta = read(sys.argv[3], int); J = theta[0]; assert len(theta) == J + 1          # theta[n] = 1000 theta_n for n >= 1
grid = read(sys.argv[4], float); K = len(grid) - 1
assert grid[0] == 0 and grid[-1] == 1 and all(a < b for a, b in zip(grid, grid[1:]))
INF = np.inf
up = lambda x: np.nextafter(x, INF)
down = lambda x: np.nextafter(x, -INF)

# ---------- numbers: intervals of nonnegative numbers, plain numbers, and a+b*eps with eps^2=0 (all with numpy arrays)
class Interval:
    __slots__ = ("l", "h")
    def __init__(s, l, h): s.l = l; s.h = h
    def __add__(s, o):
        h = s.h + o.h
        return Interval(np.maximum(0.0, down(s.l + o.l)), np.where(h == 0, 0.0, up(h)))
    def __mul__(s, o):
        return Interval(np.maximum(0.0, down(s.l * o.l)), np.where((s.h == 0) | (o.h == 0), 0.0, up(s.h * o.h)))
class Plain:
    __slots__ = ("l",)
    def __init__(s, l, h=None): s.l = l if h is None else (l + h) / 2
    def __add__(s, o): return Plain(s.l + o.l)
    def __mul__(s, o): return Plain(s.l * o.l)
class Dual:
    __slots__ = ("a", "b")
    def __init__(s, a, b=None): s.a = a; s.b = b                                  # b=None means b=0
    def __add__(s, o): return Dual(s.a + o.a, s.b if o.b is None else (o.b if s.b is None else s.b + o.b))
    def __mul__(s, o):
        b = None
        if s.b is not None: b = s.b * o.a
        if o.b is not None: b = s.a * o.b if b is None else b + s.a * o.b
        return Dual(s.a * o.a, b)

# ---------- first phase
iv.prec = 600
ONE, ZERO = iv.mpf(1), iv.mpf(0)
def total(terms):
    s = ZERO
    for z in terms: s = s + z
    return s
def doubles(x):                                                                   # outward rounding to double precision
    if x.b == 0: return (0.0, 0.0)
    return (max(0.0, float(down(float(mpf(x.a))))), float(up(float(mpf(x.b)))))
milli = lambda n, i: min(1000, max(0, theta[n] - 1000 * i))
pi = [None] + [[iv.mpf(milli(n, i)) / 1000 for i in range(d + 1)] for n in range(1, J + 1)]
co = [None] + [[iv.mpf(1000 - milli(n, i)) / 1000 for i in range(d + 1)] for n in range(1, J + 1)]
p = [[ZERO] * d + [ONE]]; P = [ONE]
al, ga, be, de, si = [None], [None], [None], [None], [None]
D = range(1, d + 1)
for n in range(1, J + 1):
    l = [x / P[-1] for x in p[-1]]
    a = total(l[i] * pi[n][i] for i in D)
    g = total(l[i] * pi[n][i] * (1 - a) ** (i - 1) for i in D)
    b = total(l[i] * pi[n][i] * (1 - (1 - a) ** (i - 1)) for i in D if i > 1)
    s = total(l[i] * co[n][i] * (1 - g) ** (i - 1) for i in D)
    r = total(l[i] * co[n][i] * (1 - (1 - g) ** (i - 1)) for i in D if i > 1)
    al.append(a); ga.append(g); be.append(b); de.append(r); si.append(s); P.append(P[-1] * s)
    p.append([ZERO] + [total(p[n - 1][i] * co[n][i] * comb(i - 1, k - 1) * s ** (k - 1) * (b + r) ** (i - k)
                             for i in range(k, d + 1)) for k in D])
pi = [None] + [[doubles(x) for x in r] for r in pi[1:]]; co = [None] + [[doubles(x) for x in r] for r in co[1:]]
al, ga, be, de, si = [[None] + [doubles(x) for x in z[1:]] for z in (al, ga, be, de, si)]; P = [doubles(x) for x in P]

# ---------- the polynomials H; a type is a pair (letter, round) or "e"
def constants(T, dual):
    base = lambda c: T(np.float64(c[0]), np.float64(c[1]))
    return (lambda c: Dual(base(c))) if dual else base
def add(terms):
    r = None
    for z in terms: r = z if r is None else r + z
    return r
def polynomials(y, c, nu):
    one = c((1.0, 1.0)); number = lambda k: c((float(k), float(k))); zero = lambda z: z[1] == 0
    def powers(x):
        r = [one]
        for _ in range(d): r.append(r[-1] * x)
        return r
    difference = lambda big, small, z, m: z * add([big[i] * small[m - 1 - i] for i in range(m)])     # (small+z)^m - small^m
    W = [{d: one}]; e = [None]; h = [None]; H = {}
    for n in range(1, J + 1):
        h.append(one if nu is None else c(nu[n][1]) + c(nu[n][0]) * y["s", n])
        e.append(add([c(z) * y[k, n] for z, k in ((de[n], "r"), (be[n], "b")) if not zero(z)] or [c((0.0, 0.0))]))
        ps, pe, new = powers(c(si[n])), powers(e[n]), {}
        for k in D:
            t = add([W[n - 1][i] * c(co[n][i]) * number(comb(i - 1, k - 1)) * ps[k - 1] * pe[i - k]
                     for i in range(k, d + 1) if i in W[n - 1] and not zero(co[n][i])])
            if t is not None: new[k] = t
        W.append(new)
    R = powers(y["e"]); H["e"] = add([W[J][i] * R[i - 1] for i in W[J]])
    for n in range(J, 0, -1):
        H["s", n] = add([W[n][i] * R[i - 1] for i in W[n]])
        stay = c(si[n]) * h[n]; f = stay + e[n]; m = stay + c(de[n]) * y["r", n]; z = c(al[n]) * y["c", n]; g = c(ga[n])
        pf, pfg, pm, pmz, ps, pe = powers(f), powers(f + g), powers(m), powers(m + z), powers(c(si[n])), powers(e[n])
        w = W[n - 1]
        H["r", n] = add([w[i] * c(co[n][i]) * difference(pfg, pf, g, i - 1) for i in w if i >= 2 and not zero(co[n][i])])
        H["b", n] = add([w[i] * c(pi[n][i]) * difference(pmz, pm, z, i - 1) for i in w if i >= 2 and not zero(pi[n][i])])
        H["c", n] = add([w[i] * c(pi[n][i]) * pmz[i - 1] for i in w if not zero(pi[n][i])])
        new = []
        for i in range(d + 1):
            t = []
            if not zero(co[n][i]):
                t.append(c(co[n][i]) * add([number(comb(i, k)) * ps[k] * pe[i - k] * R[k] for k in range(i + 1)]))
                if i >= 1: t.append(c(co[n][i]) * difference(pfg, pf, g, i))
            if i >= 1 and not zero(pi[n][i]): t.append(c(pi[n][i]) * difference(pmz, pm, z, i))
            new.append(add(t) if t else c((0.0, 0.0)))
        R = new
    return H
types = [(k, n) for n in range(1, J + 1) for k in "rbcs"] + ["e"]
c0 = constants(Interval, False)
H1 = {k: (float(v.l), float(v.h)) for k, v in polynomials({k: c0((1.0, 1.0)) for k in types}, c0, None).items() if v is not None}
H1 = {k: v for k, v in H1.items() if v[1] > 0}; live = [k for k in types if k in H1]; assert all(H1[k][0] > 0 for k in live)
quotient = lambda x, y: (max(0.0, float(down(x[0] / y[1]))), float(up(x[1] / y[0])))
nu = [None]                                                                       # pairs: enclosures of nu_n and of 1-nu_n
for n in range(1, J + 1):
    f = quotient(H1["s", n], P[n]) if ("s", n) in H1 else (0.0, 0.0)
    nu.append((f, (max(0.0, float(down(1 - f[1]))), float(up(1 - f[0])))))
def evaluate(x, s, T, dual):
    """s = 1-t; returns the sums over even j and over odd j in the definition of G"""
    c = constants(T, dual); lift = (lambda z: Dual(z)) if dual else (lambda z: z); r = s * s * s
    plus, minus = {}, {}; zero = c((0.0, 0.0))
    for j in range(2, q + 1):
        c1 = lift(constants(T, False)(quotient((q - j, q - j), (q, q)) if j < q else (0.0, 0.0)) * r)
        c2 = lift(constants(T, False)(quotient((j, j), (q, q))) * r)
        H = polynomials({k: (c1 + c2 * x[k] if k in H1 else zero) for k in types}, c, nu)
        f = c((float((j - 1) * comb(q, j)),) * 2) * lift(s)
        for k in live:
            v = f * c(quotient((1.0, 1.0), H1[k])) * H[k]; part = plus if j % 2 == 0 else minus
            part[k] = part[k] + v if k in part else v
    return plus, minus

# ---------- candidates in double precision, for all inner grid points at once
start = time.time(); tt = np.array(grid[1:-1]); sp = Plain(1 - tt); x = {k: np.ones(K - 1) for k in live}; old = None
for it in range(1, 5001):
    a, b = evaluate({k: Plain(x[k]) for k in live}, sp, Plain, False)
    diff = {k: a[k].l - b[k].l - x[k] for k in live}; size = np.max([np.abs(diff[k]) for k in live], axis=0)
    x = {k: x[k] + diff[k] for k in live}
    if np.max(size) < 1e-12: break
    if it % 15 == 0 and old is not None:                                          # extrapolation of a geometric sequence
        ratio = np.clip(size / np.maximum(old, 1e-300), 0, 0.98); factor = np.where(size > 1e-11, ratio / (1 - ratio), 0.0)
        x = {k: np.clip(x[k] + factor * diff[k], 0, 1) for k in live}
    old = size
print("Curated by Paata Ivanisvili")
print("d=%d q=%d J=%d, %d intervals, %d types of positive probability" % (d, q, J, K, len(live)))
print("candidates x: %d iterations, last change %.1e" % (it, np.max(size)), flush=True)
v = {k: np.ones(K - 1) for k in live}; old = None
for it in range(1, 3001):
    a, b = evaluate({k: Dual(Plain(x[k]), Plain(v[k])) for k in live}, sp, Plain, True)
    diff = {k: 1 + a[k].b.l - b[k].b.l - v[k] for k in live}; size = np.max([np.abs(diff[k]) for k in live], axis=0)
    v = {k: v[k] + diff[k] for k in live}
    if np.max(size / np.max([v[k] for k in live], axis=0)) < 1e-4: break
    if it % 15 == 0 and old is not None:
        ratio = np.clip(size / np.maximum(old, 1e-300), 0, 0.98); v = {k: v[k] + ratio / (1 - ratio) * diff[k] for k in live}
    old = size
assert all(np.all(v[k] > 0) for k in live)
print("weights v: %d iterations, largest component %.1f" % (it, max(np.max(v[k]) for k in live)), flush=True)
EPS = 1e-7
low = {k: np.maximum(0.0, x[k] - EPS * v[k]) for k in live}; hat = {k: np.minimum(1.0, x[k] + EPS * v[k]) for k in live}

# ---------- the checks, with intervals
s = Interval(down(1 - tt), up(1 - tt))
a, b = evaluate({k: Interval(low[k], low[k]) for k in live}, s, Interval, False)
b1 = all(np.all(down(a[k].l - b[k].h) >= low[k]) and np.all(low[k] <= hat[k]) for k in live)
print("(b), lower bounds:", b1, flush=True)
a, b = evaluate({k: Interval(hat[k], hat[k]) for k in live}, s, Interval, False)
b2 = all(np.all(up(a[k].h - b[k].l) <= hat[k]) for k in live)
print("(b), upper bounds:", b2, flush=True)
g = np.array(grid); s = Interval(np.maximum(0.0, down(1 - g[1:])), np.minimum(1.0, up(1 - g[:-1])))
low = {k: np.append(low[k], 0.0) for k in live}; top = {k: np.append(1.0, hat[k]) for k in live}
v = {k: np.append(1.0, v[k]) for k in live}
ordered = all(np.all(low[k] <= top[k]) for k in live)
a, b = evaluate({k: Dual(Interval(low[k], top[k]), Interval(v[k], v[k])) for k in live}, s, Interval, True)
eta = np.max([up(up(a[k].b.h - b[k].b.l) / v[k]) for k in live], axis=0); i = int(np.argmax(eta))
print("(a): boxes ordered: %s; largest eta %.6f on [%.6f,%.6f]" % (ordered, eta[i], grid[i], grid[i + 1]))
print("RESULT:", "VERIFIED" if (b1 and b2 and ordered and eta[i] < 0.996) else "NOT VERIFIED", "(%.0f seconds)" % (time.time() - start))
