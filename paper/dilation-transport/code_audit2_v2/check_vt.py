"""Paper audit 2 (v2): independent check of Proposition VT (computer-assisted obstruction for variable-time
Jacobian estimates along the plan).  Written from the statement and the proof in main.tex, without reusing
code/h2_vt_recheck.py.

(1) closed core of A = K \\ B: exact rational evaluation of sup over intervals [x,y] / [y,x] of
    |B cap Delta| - delta |Delta| at candidate endpoints, on every component of K minus closure(B); plus a
    float brute-force scan of the delta-property on a grid (intervals with both endpoints on a fine grid).
(2) forced times x^(j), tau^(j) at 60 digits with an own bisection; the bound sum mu_C(...) s^tau^(j).
(3) the greedy time function (tau = tau^(j) on (x^(j+1), x^(j)]) is admissible: Z maps each piece onto
    (r_{4-j}, l_{5-j}] inside A and is nondecreasing, so the bound is attained (sharpness check).
(4) interval-arithmetic enclosure (mpmath.iv) with crossing points certified by own interval bisection."""
from fractions import Fraction as Fr
import mpmath as mp

LAM = ('3.835734831176888', '1.2010911045230035')
DEL = '0.24551885394125328'
BS = [('0.1710214400206741', '0.2053970499797168'), ('0.5321604734743441', '0.5936392227142698'),
      ('0.711486824117758', '0.7494289940071309'), ('0.8259572221703992', '0.8750857303775903')]

# ---------------------------------------------------------------- (1) closed core, exact
d = Fr(DEL)
B = [(Fr(l), Fr(r)) for l, r in BS]


def meas(x, y):
    return sum(max(Fr(0), min(r, y) - max(l, x)) for l, r in B)


def excess_right(x):     # sup_{y in (x,1)} |B cap (x,y)| - d (y-x): attained at some r_j > x (or 0 as y -> x)
    return max([Fr(0)] + [meas(x, r) - d * (r - x) for l, r in B if r > x])


def excess_left(x):      # sup_{y in (0,x)} |B cap (y,x)| - d (x-y): attained at some l_j < x
    return max([Fr(0)] + [meas(l, x) - d * (x - l) for l, r in B if l < x])


comps = [(Fr(0), B[0][0])] + [(B[i][1], B[i + 1][0]) for i in range(3)] + [(B[3][1], Fr(1))]
print("(1) closed core on the components of K minus closure(B):")
for c0, c1 in comps:
    # on each component every constraint is affine in x, so the feasible set is an interval;
    # locate it by scanning exactly on a fine rational grid and refining the boundary by bisection
    n = 2000
    grid = [c0 + (c1 - c0) * Fr(i, n) for i in range(1, n)]
    feas = [x for x in grid if excess_right(x) <= 0 and excess_left(x) <= 0]
    if not feas:
        print(f"    ({float(c0):.6f},{float(c1):.6f}): empty on a grid of {n - 1} exact points")
        continue
    lo, hi = min(feas), max(feas)
    a_, b_ = hi, c1
    for _ in range(80):
        mid = (a_ + b_) / 2
        if excess_right(mid) <= 0 and excess_left(mid) <= 0:
            a_ = mid
        else:
            b_ = mid
    print(f"    ({float(c0):.6f},{float(c1):.6f}): feasible from {float(lo):.6f} up to {float(a_):.12f}")
x0 = B[0][1] - (B[0][1] - B[0][0]) / d
print(f"    claimed x0 = r1 - (r1-l1)/delta = {float(x0):.12f}; exact checks: x0 in core: "
      f"{excess_right(x0) <= 0 and excess_left(x0) <= 0}, x0+1e-15 not in core: {excess_right(x0 + Fr(1, 10**15)) > 0}")
# the constraint at r_j for x < l1 is |B cap (x, r_j)| <= d (r_j - x); list the thresholds
cum = Fr(0)
for j, (l, r) in enumerate(B, 1):
    cum += r - l
    print(f"    threshold from r_{j}: x <= {float(r - cum / d):.9f}")

# float brute force of the delta-property for points of (0, x0] and a few points beyond
import numpy as np
Bf = [(float(l), float(r)) for l, r in B]
df = float(d)


def measf(x, y):
    return sum(max(0.0, min(r, y) - max(l, x)) for l, r in Bf)


ys = np.concatenate([np.linspace(1e-6, 1 - 1e-6, 3001), [e for lr in Bf for e in lr]])
bad = 0
for x in np.linspace(1e-4, float(x0) - 1e-9, 200):
    for y in ys:
        if y == x:
            continue
        if measf(min(x, y), max(x, y)) > df * abs(x - y) + 1e-12:
            bad += 1
print(f"    float brute force: violations of the delta-property at 200 points of (0,x0) against "
      f"{len(ys)} other endpoints: {bad}")

# ---------------------------------------------------------------- (2) forced times, 60 digits
mp.mp.dps = 60
lam = mp.mpf(LAM[0]) * mp.mpf(LAM[1])
dl = mp.mpf(DEL)
Bm = [(mp.mpf(l), mp.mpf(r)) for l, r in BS]
X0 = mp.mpf(x0.numerator) / x0.denominator
E1 = mp.exp(-lam)
F = lambda x: (1 - mp.exp(-lam * x)) / (1 - E1)
Finv = lambda w: -mp.log(1 - w * (1 - E1)) / lam
s = F(X0)
T = lambda x: Finv(F(x) / s)
Z = lambda x, th: th * x + (1 - th) * T(x)


def bisect(f, a, b, it=220):
    fa = f(a)
    for _ in range(it):
        m = (a + b) / 2
        if (f(m) > 0) == (fa > 0):
            a, fa = m, f(m)
        else:
            b = m
    return (a + b) / 2


xs, taus = [X0], [mp.mpf(0)]
for j in range(1, 5):
    l, r = Bm[4 - j]                    # r_{5-j}, l_{5-j} with 0-based index 4-j
    th = taus[-1]
    xj = bisect(lambda x: Z(x, th) - r, mp.mpf('1e-30'), xs[-1])
    tj = (T(xj) - l) / (T(xj) - xj)
    xs.append(xj)
    taus.append(tj)
xs.append(mp.mpf(0))
masses = [(F(xs[j]) - F(xs[j + 1])) / s for j in range(5)]
bound = sum(masses[j] * s**taus[j] for j in range(5))
muA = 1 - sum(F(r) - F(l) for l, r in Bm)
print(f"(2) lambda={mp.nstr(lam, 18)}  s={mp.nstr(s, 16)}  s^delta={mp.nstr(s**dl, 16)}  mu(A)={mp.nstr(muA, 16)}")
print("    x^(j):", [mp.nstr(x, 8) for x in xs[1:5]])
print("    tau^(j):", [mp.nstr(t, 6) for t in taus])
print("    masses:", [mp.nstr(m_, 5) for m_ in masses])
print(f"    bound = {mp.nstr(bound, 25)}   phi(s) - bound = {mp.nstr(s**dl - bound, 10)}")

# ---------------------------------------------------------------- (3) greedy tau is admissible
ok = True
for j in range(5):
    # piece j = (x^(j+1), x^(j)] with time tau^(j); 1-based: Z(x^(j)) = l_{5-j} (j>=1), Z(x0) = 1 (j=0),
    # Z(x^(j+1)) = r_{4-j} (j<=3), Z(0+) = 0 (j=4).  0-based list index of interval i (1-based) is i-1.
    th = taus[j]
    zr = Z(xs[j], th)
    zl = Z(xs[j + 1], th) if j < 4 else mp.mpf(0)
    if j == 0:
        ok &= abs(zr - 1) < mp.mpf(10)**-50
    else:
        ok &= abs(zr - Bm[4 - j][0]) < mp.mpf(10)**-50
    if j < 4:
        ok &= abs(zl - Bm[3 - j][1]) < mp.mpf(10)**-50
    for (l, r) in Bm:                       # the image (zl, zr] of the piece avoids B
        if not (zr <= l + mp.mpf(10)**-50 or zl >= r - mp.mpf(10)**-50):
            ok = False
    if j >= 1:                              # downward jump of tau, upward jump of Z at x^(j)
        ok &= taus[j] > taus[j - 1] and Z(xs[j], taus[j - 1]) >= Z(xs[j], taus[j])
print(f"(3) greedy time function admissible (images of the pieces lie in A, Z nondecreasing): {ok}")

# ---------------------------------------------------------------- (4) interval enclosure
iv = mp.iv
iv.dps = 60
lamI = iv.mpf(LAM[0]) * iv.mpf(LAM[1])
E1I = iv.exp(-lamI)
FI = lambda x: (1 - iv.exp(-lamI * x)) / (1 - E1I)
FinvI = lambda w: -iv.log(1 - w * (1 - E1I)) / lamI
X0I = iv.mpf(x0.numerator) / x0.denominator
sI = FI(X0I)
TI = lambda x: FinvI(FI(x) / sI)
BI = [(iv.mpf(l), iv.mpf(r)) for l, r in BS]


def Zsup(x, th):     # upper end of Z over x in the (point) interval and th in the interval th (Z decreasing in th)
    return (TI(x) - iv.mpf(th.a) * (TI(x) - x)).b


def Zinf(x, th):
    return (TI(x) - iv.mpf(th.b) * (TI(x) - x)).a


thI = iv.mpf(0)
xrI = X0I
total = iv.mpf(0)
for j in range(1, 5):
    l, r = BI[4 - j]
    # certify an enclosure [xa, xb] of the crossing point: Z(xa) < r and Z(xb) > r for all th in thI
    approx = xs[j]
    w = mp.mpf('1e-45')
    while True:
        xa, xb = iv.mpf(approx - w), iv.mpf(approx + w)
        if Zsup(xa, thI) < r.a and Zinf(xb, thI) > r.b:
            break
        w *= 4
    xjI = iv.mpf([xa.a, xb.b])
    total += (FI(xrI) - FI(xjI)) / sI * sI ** thI
    thI = (TI(xjI) - l) / (TI(xjI) - xjI)
    xrI = xjI
total += FI(xrI) / sI * sI ** thI
phiI = sI ** iv.mpf(DEL)
lo_ = lambda v: mp.mpf(v.a.a)
hi_ = lambda v: mp.mpf(v.b.b)
print(f"(4) certified: bound in [{mp.nstr(lo_(total), 20)}, {mp.nstr(hi_(total), 20)}], width {mp.nstr(hi_(total) - lo_(total), 3)}")
print(f"               phi(s) in [{mp.nstr(lo_(phiI), 20)}, {mp.nstr(hi_(phiI), 20)}]")
print(f"               bound.b <= 0.6525379: {total.b <= mp.mpf('0.6525379')};  bound < phi(s): {total.b < phiI.a}")
