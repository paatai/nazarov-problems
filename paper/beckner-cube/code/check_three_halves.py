"""Corollary 1.4: M(x,y) = Re(x+iy)^{3/2} on R x [0,oo) (real-valued f).

(1) hypotheses (i)-(iii) of Theorem 1.3 with J = R, by finite differences on a grid
    that includes x < 0;
(2) random tests of the two-point inequality for x, a in R (x - a < 0 allowed), N = 1,2,3;
(3) random real-valued functions on {-1,1}^n, n = 1..5:  E M(f,|grad f|) <= M(E f, 0).
"""
import random
import mpmath as mp
from bc_lib import M32

mp.mp.dps = 40
rng = random.Random(32)

print("(1) grid x in [-3,3] (25 values), y in [0.01, 5] (12 values):")
h = mp.mpf(10) ** -12
lmax_ratio = mp.mpf(0)
lmin_max = -mp.inf
my_max = -mp.inf
d2_min = mp.inf
for i in range(25):
    x = -3 + mp.mpf(i) / 4
    for j in range(12):
        y = mp.mpf('0.01') * mp.power(500, mp.mpf(j) / 11)
        f0 = M32(x, y)
        Mxx = (M32(x + h, y) - 2 * f0 + M32(x - h, y)) / h ** 2
        Myy = (M32(x, y + h) - 2 * f0 + M32(x, y - h)) / h ** 2
        Mxy = (M32(x + h, y + h) - M32(x + h, y - h) - M32(x - h, y + h) + M32(x - h, y - h)) / (4 * h * h)
        My = (M32(x, y + h) - M32(x, y - h)) / (2 * h)
        A = mp.matrix([[Mxx + My / y, Mxy], [Mxy, Myy]])
        ev = sorted(mp.eigsy(A)[0])
        lmin_max = max(lmin_max, ev[0])
        lmax_ratio = max(lmax_ratio, abs(ev[1]) / abs(ev[0]))
        my_max = max(my_max, My)
    # convexity of tau -> M(x, sqrt(tau)) on tau in [0, 25]
    for j in range(1, 200):
        tau = mp.mpf(j) / 8
        e = mp.mpf(1) / 16
        d2 = M32(x, mp.sqrt(tau + e)) - 2 * M32(x, mp.sqrt(tau)) + M32(x, mp.sqrt(tau - e))
        d2_min = min(d2_min, d2)
    d2_min = min(d2_min, M32(x, mp.sqrt(2 * mp.mpf(1) / 8)) - 2 * M32(x, mp.sqrt(mp.mpf(1) / 8)) + M32(x, 0))
print("   max smallest eigenvalue of A: %s (must be < 0)" % mp.nstr(lmin_max, 4))
print("   max |largest|/|smallest| eigenvalue: %s (zero up to FD error)" % mp.nstr(lmax_ratio, 3))
print("   max M_y: %s (must be < 0)" % mp.nstr(my_max, 4))
print("   min second difference of tau -> M(x, sqrt tau), step 1/16 on [0, 25]: %s (must be >= 0)"
      % mp.nstr(d2_min, 4))


def norm(v):
    return mp.sqrt(sum(c * c for c in v))


def rand_vec(N, lo, hi):
    r = mp.mpf(10) ** mp.mpf(rng.uniform(lo, hi))
    g = [mp.mpf(rng.gauss(0, 1)) for _ in range(N)]
    n = norm(g)
    return [r * c / n for c in g]


print("\n(2) two-point inequality for x, a in R:")
for N in (1, 2, 3):
    neg = 0
    dmin = mp.inf
    cnt = 0
    for _ in range(2000):
        x = mp.mpf(rng.uniform(-1, 1))
        a = mp.mpf(rng.uniform(-3, 3))
        y = rand_vec(N, -3, 1)
        b = rand_vec(N, -3, 1)
        yp = [u + w for u, w in zip(y, b)]
        ym = [u - w for u, w in zip(y, b)]
        D = 2 * M32(x, norm(y)) - M32(x + a, mp.sqrt(a * a + norm(yp) ** 2)) \
            - M32(x - a, mp.sqrt(a * a + norm(ym) ** 2))
        cnt += 1
        neg += D < 0
        dmin = min(dmin, D)
    print("   N=%d: %d tests, %d violations, min deficit %s" % (N, cnt, neg, mp.nstr(dmin, 4)))


def grad_norms(f, n):
    res = []
    for x in range(2 ** n):
        s = sum(((f[x] - f[x ^ (1 << j)]) / 2) ** 2 for j in range(n))
        res.append(mp.sqrt(s))
    return res


print("\n(3) real-valued f on {-1,1}^n: max of E M(f,|grad f|) - M(E f, 0) (must be <= 0)")
for n in range(1, 6):
    worst = -mp.inf
    for trial in range(300):
        if trial % 3 == 0:
            f = [mp.mpf(rng.gauss(0, 1)) for _ in range(2 ** n)]
        elif trial % 3 == 1:
            f = [mp.mpf(rng.gauss(0.5, 0.3)) for _ in range(2 ** n)]
        else:
            f = [mp.mpf(rng.choice([-1, 1]) * rng.random() ** 3) for _ in range(2 ** n)]
        g = grad_norms(f, n)
        Ef = sum(f) / 2 ** n
        val = sum(M32(fx, gx) for fx, gx in zip(f, g)) / 2 ** n - M32(Ef, 0)
        worst = max(worst, val)
    print("   n=%d: 300 functions, max %s" % (n, mp.nstr(worst, 4)))
