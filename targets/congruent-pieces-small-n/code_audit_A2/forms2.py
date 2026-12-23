# Curated by Paata Ivanisvili
# Every closing equation, linear form, area, discriminant and residue quoted in constructor_A2.md, recomputed from the polygon itself
# (corners placed in the plane, shoelace area, homomorphism chi evaluated on the directions).  50 digits, random parameters.
from mpmath import mp, mpf, cos, sin, pi, sqrt, matrix, lu_solve
import random
mp.dps = 50
random.seed(7)
EPS = mpf(10) ** -40
R3, R2 = sqrt(3), sqrt(2)
d2r = lambda x: mpf(x) * pi / 180
C = lambda x: cos(d2r(x))
S = lambda x: sin(d2r(x))
bad = []

def check(name, ok):
    print(("ok    " if ok else "WRONG ") + name)
    if not ok:
        bad.append(name)

def dirs(ang):
    d = [mpf(0)]
    for a in ang[1:]:
        d.append(d[-1] + 180 - a)
    return d

def closed(ang, s):
    d = dirs(ang)
    return abs(sum(x * C(t) for x, t in zip(s, d))) < EPS and abs(sum(x * S(t) for x, t in zip(s, d))) < EPS

def area(ang, s):  # unit: sqrt(3)/4
    x = y = mpf(0)
    P = []
    for l, t in zip(s, dirs(ang)):
        P.append((x, y))
        x += l * C(t)
        y += l * S(t)
    return sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P))) / 2 / (R3 / 4)

def solve(ang, free):
    """complete the side vector: free = {index: value}; two unknown sides from the closing equations"""
    d = dirs(ang)
    u = [i for i in range(len(ang)) if i not in free]
    A = matrix([[C(d[i]) for i in u], [S(d[i]) for i in u]])
    b = matrix([-sum(v * C(d[i]) for i, v in free.items()), -sum(v * S(d[i]) for i, v in free.items())])
    x = lu_solve(A, b)
    s = [None] * len(ang)
    for i, v in free.items():
        s[i] = v
    s[u[0]], s[u[1]] = x[0], x[1]
    return s

def eta(ang, unit, order):
    """chi(e^{i unit m}) = exp(2 pi i m/order) on the directions of the sides; order such that chi(e^{i 60}) = -1"""
    return [mp.expjpi(2 * t / unit / order) for t in dirs(ang)]

r = lambda: mpf(random.randint(100, 999)) / 100
close = lambda a, b: abs(a - b) < EPS

# ---------- pentagons ----------
for _ in range(20):
    s3, s4, s5 = r(), r(), r()
    a = [60, 90, 120, 150, 120]
    s = [s4 + (R3 * s3 + s5) / 2, (R3 * s5 - s3) / 2, s3, s4, s5]
    ok2 = closed(a, s)
    a = [60, 90, 150, 120, 120]
    s = [s4 + (s3 + s5) / 2, R3 / 2 * (s5 - s3), s3, s4, s5]
    ok3 = closed(a, s)
    x, y, z = r(), r(), r()
    ab_, bd, de, ec = None, x, y, z
    ca = 2 * bd + R2 * de + ec
    o1 = closed([30, 90, 135, 165, 120], [R2 / 2 * de + R3 / 2 * (ec + ca), bd, de, ec, ca])
    be, ed, dc = x, y, z
    ca = 2 * be + 2 * C(15) * ed + dc
    o2 = closed([30, 90, 165, 135, 120], [S(15) * ed + R3 / 2 * (dc + ca), be, ed, dc, ca])
    be, ec, cd = x, y, z
    da = 2 * be + 2 * C(15) * ec + 2 * S(15) * cd
    o3 = closed([30, 90, 165, 120, 135], [S(15) * ec + C(15) * cd + R3 / 2 * da, be, ec, cd, da])
    dc, ce, ea = x, y, z
    o4 = closed([30, 90, 135, 120, 165], [R2 / 2 * dc + C(15) * ce + R3 / 2 * ea, S(15) * ce + ea / 2 - R2 / 2 * dc, dc, ce, ea])
    yy = mpf(random.randint(12100, 17900)) / 100
    zz = 300 - yy
    if 120 < zz < 180:
        f3, f4, f5 = r(), r(), r()
        a = [120, 60, 60, yy, zz]
        s = solve(a, {2: f3, 3: f4, 4: f5})
        ZO = f4 * S(180 - yy) / S(120)
        YO = f4 * S(180 - zz) / S(120)
        o5 = closed(a, s) and close(s[1], s[0] + s[4] + ZO) and close(s[0], s[2] + YO)
    res = [o5, ok2, ok3, o1, o2, o3, o4]
    if not all(res):
        break
for name, ok in zip(("2.1 (P1): s1 = s3 + |YO|, s2 = s1 + s5 + |ZO|", "2.2 (P2)", "2.3 (P3)", "2.4 (a,b,d,e,c)", "2.4 (a,b,e,d,c)", "2.4 (a,b,e,c,d)", "2.4 (a,b,d,c,e)"), res):
    check("closing equations " + name, ok)
check("2.4 constants: sqrt3 cos15 > 1, cos15 + sqrt3 sin15 > 1, (1-sqrt2/2)/(sqrt3/2) < 0.34, sin15 + 1/2 < 0.76, sqrt2/2 + sqrt3/2 > 1",
      R3 * C(15) > 1 and C(15) + R3 * S(15) > 1 and (1 - R2 / 2) / (R3 / 2) < mpf("0.34") and S(15) + mpf(1) / 2 < mpf("0.76") and R2 / 2 + R3 / 2 > 1
      and mpf("0.34") * mpf("0.76") * R2 < 1)

# ---------- section 3 ----------
x, y = r() + 10, r()
check("3.1 trapezoid 60,150,30,120", closed([60, 150, 30, 120], [x, R3, x + 1, 1]) and close(area([60, 150, 30, 120], [x, R3, x + 1, 1]), 2 * x + 1))
check("3.2 order 60,60,90,150", closed([60, 60, 90, 150], [2 * x - y, x, R3 * (x - y), y]))
s2, s3 = r(), r()
s = solve([60, 40, 160, 100], {1: s2, 2: s3})
check("3.3 order 60,40,160,100", close(s[3] * S(60), s2 * S(40) + s3 * S(20)) and close(s[0], s2 * C(40) + s3 * C(20) + s[3] / 2)
      and C(40) + S(40) / 2 / S(60) > mpf("1.13") and C(20) + S(20) / 2 / S(60) > mpf("1.13"))

# ---------- section 4 ----------
def forms(name, ang, s, eta0, ell0, A0, unit=30, order=4):
    # u -> u^3 for multiples of 30: chi(e^{i30}) = i, i.e. exp(2 pi i/4)
    e = eta(ang, unit, order)
    ok = closed(ang, s) and all(close(p, q) for p, q in zip(e, eta0)) and close(sum(p * q for p, q in zip(e, s)), ell0) and close(area(ang, s), A0)
    check(name, ok)

I = mp.mpc(0, 1)
l, x = r(), r()
forms("6.1/4.3 trapezoid 60,60,120,120", [60, 60, 120, 120], [x + l, l, x, l], [1, 1, -1, 1], 3 * l, l * (2 * x + l))
forms("4.7 trapezoid 60,90,90,120", [60, 90, 90, 120], [x + l / 2, R3 / 2 * l, x, l], [1, -I, -1, 1], 3 * l / 2 - I * R3 / 2 * l, (2 * x + l / 2) * l)
forms("4.8 trapezoid 60,30,150,120", [60, 30, 150, 120], [x + 2 * l, R3 * l, x, l], [1, I, -1, 1], 3 * l + I * R3 * l, 2 * (x + l) * l)
z = x + r()
forms("4.9 order 30,90,120,120", [30, 90, 120, 120], [R3 * z, x, z - x, z + x], [1, -I, I, -I], R3 * z - 3 * I * x, z * z + 2 * x * z - x * x)
y = r()
forms("4.9 order 30,120,90,120", [30, 120, 90, 120], [x + R3 * y, x, y, y + R3 * x], [1, -1, I, -I], R3 * (y - I * x), x * x + y * y + 2 * R3 * x * y)
for th, sg in ((90, -1), (30, 1), (150, 1)):
    ang = [60, th, 120, 180 - th]
    s = solve(ang, {0: mpf(5), 1: mpf(3)})
    T, q = s[0] + s[3], s[1] - s[2]
    forms("4.6 cyclic theta=%d" % th, ang, s, [1, sg * I, -sg * I, 1], T + sg * I * q, (T * T - q * q) / 3)
    if th == 90:
        ok = close(s[0], T / 2 - q / 2 / R3) and close(s[3], T / 2 + q / 2 / R3) and close(s[1], T / 2 / R3 + q / 2) and close(s[2], T / 2 / R3 - q / 2)
        rho = (R3 - 1) / 2 / R3 / ((1 + R3) / 2 / R3)
        want = 2 - R3
    elif th == 30:
        ok = close(s[0], T - q / R3) and close(s[1], T / R3) and close(s[3], q / R3) and close(s[2], T / R3 - q)
        rho = (1 - 1 / R3) / (1 / R3)
        want = R3 - 1
    else:
        ok = close(s[0], -q / R3) and close(s[1], T / R3 + q) and close(s[3], T + q / R3) and close(s[2], T / R3)
        rho = (-1 / R3) / (1 / R3 + 1)
        want = (1 - R3) / 2
    check("4.6 theta=%d: sides in T, q; a/b modulo Y = %s" % (th, mp.nstr(want, 6)), ok and close(rho, want))

for _ in range(50):
    n, a1, a4 = random.randint(1, 60), random.randint(-60, 60), random.randint(-60, 60)
    X, Z = r(), r()
    # quadratic forms of the table in 4.9 and (4.5)
    q1 = (a4 * X + a1 / R3 * Z) ** 2 - n * (Z * Z + 2 * X * Z - X * X)
    ok = close(q1, (a4 ** 2 + n) * X * X + 2 * (a1 * a4 / R3 - n) * X * Z + (mpf(a1) ** 2 / 3 - n) * Z * Z)
    ok &= close((a1 * a4 / R3 - n) ** 2 - (a4 ** 2 + n) * (mpf(a1) ** 2 / 3 - n), n * (2 * n + a4 ** 2 - mpf(a1) ** 2 / 3 - 2 / R3 * a1 * a4))
    q2 = 3 * n * (X * X + Z * Z + 2 * R3 * X * Z) - (a1 * Z + a4 * X) ** 2
    ok &= close(q2, (3 * n - a4 ** 2) * X * X + 2 * (3 * R3 * n - a1 * a4) * X * Z + (3 * n - a1 ** 2) * Z * Z)
    ok &= close((3 * R3 * n - a1 * a4) ** 2 - (3 * n - a4 ** 2) * (3 * n - a1 ** 2), 3 * n * (6 * n + a1 ** 2 + a4 ** 2 - 2 * R3 * a1 * a4))
    ok &= (a1 * a4) ** 2 - (3 * n + a4 ** 2) * (a1 ** 2 - 3 * n) == 3 * n * (3 * n + a4 ** 2 - a1 ** 2)
    if not ok:
        break
check("4.5 and table of 4.9: quadratic equations and discriminants", ok)
ok = True
for p in (5, 7, 11, 13):
    for al1 in range(-p, p + 1):
        for al4 in range(-p, p + 1):
            L = 2 * al1 + 2 * al4 / R3
            x = (L * L / (2 * p) - 2) / 4
            ok &= close(x, mpf(3 * al1 ** 2 + al4 ** 2) / (6 * p) - mpf(1) / 2 + mpf(al1 * al4) / (3 * p) * R3)
            L = 2 * al1 - 2 * al4 / R3
            x = L * L / (4 * p) - 1
            ok &= close(x, mpf(3 * al1 ** 2 + al4 ** 2) / (3 * p) - 1 - mpf(2 * al1 * al4) / (3 * p) * R3)
check("4.7, 4.8: X_0 and X_1", ok)
ok = True
for w in range(1, 40, 2):
    v = (w * w - 3) // 2
    m = v + 3
    ok &= v % 2 == 1 or v == -1
    ok &= 6 * v + 9 == 3 * w * w and m * m - 3 * w * w == v * v
    for p in (5, 7, 11, 101):
        X, Y = m + w * R3, mpf(p)
        T, q = (X + Y) / 2, (X - Y) / 2
        ok &= close(((p - v) * T + (p + v) * q), p * (X - v)) and close(6 * p * X * Y, (p * X - v * Y) ** 2)
check("4.6: v odd, 6v+9 = 3w'^2, norm of X = v^2, (4.7) solves (4.5)", ok)
# eighth roots of unity, 4.11
z8 = mp.expjpi(mpf(1) / 4)
for ang, want in (([30, 45, 120, 165], [1, z8, -z8, -I]), ([30, 45, 165, 120], [1, z8, I, -I]), ([30, 120, 45, 165], [1, -1, -z8, -I])):
    check("4.11 eta for %s" % ang, all(close(a, b) for a, b in zip(eta(ang, 15, 8), want)))
print("ALL OK" if not bad else "ERRORS: %s" % bad)
