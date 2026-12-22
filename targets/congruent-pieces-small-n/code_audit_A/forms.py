# Curated by Paata Ivanisvili
# Check of all parametrisations, forms l(s) and areas used in Sections 6-8 (random parameters, 50 digits).
import random
import mpmath as mp
mp.mp.dps = 50
random.seed(5)
I, D = mp.mpc(0, 1), mp.pi / 180
r3, r2 = mp.sqrt(3), mp.sqrt(2)
rnd = lambda: mp.mpf(random.randint(1, 10 ** 6)) / 10 ** 5
bad = 0


def data(ang, s, c):
    k = len(ang)
    u, eta = [mp.mpc(1)], [mp.mpc(1)]
    for j in range(1, k):
        u.append(u[-1] * mp.exp(I * (180 - ang[j]) * D))
        eta.append(-eta[-1] / c[j])
    clo = sum(x * y for x, y in zip(s, u))
    A = 2 / r3 * sum(s[i] * s[j] * mp.im(mp.conj(u[i]) * u[j]) for i in range(k) for j in range(i + 1, k))
    return clo, A, sum(x * y for x, y in zip(s, eta)), u, eta


def cube(ang):
    return [mp.exp(3 * I * a * D) for a in ang]


def test(name, ang, s, A=None, l=None, c=None):
    global bad
    clo, a, ell, u, eta = data(ang, s, c or cube(ang))
    ok = abs(clo) < 1e-35 and (A is None or abs(a - A) < 1e-30) and (l is None or abs(ell - l) < 1e-30)
    bad += not ok
    print("%-34s %s" % (name, "ok" if ok else "MISMATCH clo=%s dA=%s dl=%s" % (mp.nstr(abs(clo), 3), None if A is None else mp.nstr(abs(a - A), 3), None if l is None else mp.nstr(abs(ell - l), 3))))
    return u, eta


for rep in range(2):
    x, y, g, h, w, l, t, m = (rnd() for _ in range(8))
    test("6.1 (60,60,120,120)", (60, 60, 120, 120), (x + l, l, x, l), l * (2 * x + l), 3 * l)
    th = mp.mpf(random.randint(100, 17900)) / 100       # 6.2: solve for c,d from a,b
    z, ze = mp.exp(I * th * D), mp.exp(I * 60 * D)
    M = mp.matrix([[mp.re(-ze / z), mp.re(-ze)], [mp.im(-ze / z), mp.im(-ze)]])
    v = -(x - y / z)
    sol = mp.lu_solve(M, mp.matrix([mp.re(v), mp.im(v)]))
    a, b, c_, d = x, y, sol[0], sol[1]
    T, q = a + d, b - c_
    for Z in (1, -1):
        test("6.2 theta=%s Z=%d" % (mp.nstr(th, 6), Z), (60, th, 120, 180 - th), (a, b, c_, d), (T * T - q * q) / 3, T - Z * q, (-1, Z, 1, -Z))
    e = (a + c_) * mp.sin((30 - th / 2) * D) - (b - d) * mp.sin((30 + th / 2) * D)
    bad += abs(e) > 1e-30
    print("(6.1), ad+bc:", abs(e) < 1e-30, abs(a * d + b * c_ - (T * T - q * q) / 3) < 1e-30)
    test("6.3 (60,90,90,120)", (60, 90, 90, 120), (x + l / 2, r3 / 2 * l, x, l), None, 1.5 * l - I * r3 / 2 * l)
    test("6.3 (60,30,150,120)", (60, 30, 150, 120), (x + 2 * l, r3 * l, x, l), None, 3 * l + I * r3 * l)
    test("6.3 (60,150,30,120)", (60, 150, 30, 120), (x, r3 * l, x + l, l), (2 * x + l) * l, I * r3 * l)
    test("6.3 (60,90,120,90)", (60, 90, 120, 90), (r3 * x - y, x + r3 * y, x - r3 * y, r3 * x + y), 4 * (x * x - y * y), 2 * r3 * (x - I * y))
    test("6.3 (60,30,120,150)", (60, 30, 120, 150), (r3 * x - y, x, x - r3 * y, y), x * x - y * y, r3 * x + I * r3 * y)
    sg = r3 * mp.tan(40 * D)
    f, gg = x, y
    s = [(f / sg + f + gg - gg * sg / 3) / 4, (f / sg - f + gg + gg * sg / 3) / 4, (f / sg + f - gg + gg * sg / 3) / 4, (-f / sg + f + gg + gg * sg / 3) / 4]
    test("6.4 (60,80,120,100)", (60, 80, 120, 100), s, f * gg / 3, f, (-1, 1, 1, -1))
    bad += abs(sg ** 3 + 9 * sg ** 2 - 9 * sg - 9) > 1e-40
    test("7.1 (30,90,120,120)", (30, 90, 120, 120), (3 * g, h, r3 * g - h, r3 * g + h), 3 * g * g - h * h + 2 * r3 * g * h, 3 * g - 3 * I * h)
    test("7.1 general", (30, 90, 120, 120), (r3 * (x + y), x, y, 2 * x + y), None, r3 * (x + y) - 3 * I * x)
    test("7.1 (30,120,90,120)", (30, 120, 90, 120), (x + r3 * y, x, y, y + r3 * x), x * x + y * y + 2 * r3 * x * y, r3 * (y - I * x))
    test("7.1 (60,60,90,150)", (60, 60, 90, 150), (x + r3 * w, x, 3 * w, x - r3 * w), x * x - 3 * w * w + 2 * r3 * x * w, 3 * x - 3 * I * w)
    test("7.1 general", (60, 60, 90, 150), (2 * x - y, x, r3 * (x - y), y), None, 3 * x - I * r3 * (x - y))
    test("7.1 (60,90,60,150)", (60, 90, 60, 150), (g, h, r3 * g - h, r3 * h - g), 2 * r3 * g * h - g * g - h * h, r3 * (h - I * g))
    test("8.1 (120,60,60,150,150)", (120, 60, 60, 150, 150), (x, y, x - w, r3 * w, y - x - w), x * (2 * y - x) - w * w, 3 * x + I * r3 * w)
    a, b, r = x, y, t
    s = ((r + 1) * (a - r3 * b), 3 * b, a - r3 * b, r * a - (r + 1) * r3 * b, a + r3 * b)
    test("8.2 (60,90,150,120,120)", (60, 90, 150, 120, 120), s, (2 * r + 1) * a * a - (6 * r + 9) * b * b, 3 * (a - I * b))
    s4 = s[3]
    bad += abs(2 * s4 * (a + r3 * b) + 2 * r3 * a * b + a * a - 3 * b * b - ((2 * r + 1) * a * a - (6 * r + 9) * b * b)) > 1e-25
    s = ((1 + m) * (r3 * g + h), g - r3 * h, g + r3 * h, m * (r3 * g + h), r3 * g - h)
    u, eta = test("8.3 (60,90,120,150,120)", (60, 90, 120, 150, 120), s, 2 * m * (3 * g * g - h * h) + 4 * (g * g - h * h), 2 * r3 * (g + I * h))
    sr = ((1 + m) * g, -h, h, m * g, g)
    e = sum(p * v for p, v in zip(sr, u)) - mp.exp(-I * 60 * D) * (g - I * h)
    bad += abs(e) > 1e-30
    print("8.3 Step 2 identity:", abs(e) < 1e-30, " eta_3 = i, eta_4 = -1:", abs(eta[2] - I) < 1e-30 and abs(eta[3] + 1) < 1e-30)
print("ALL OK" if bad == 0 else "PROBLEMS: %d" % bad)
