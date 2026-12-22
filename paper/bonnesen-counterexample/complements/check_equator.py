# Curated by Paata Ivanisvili
# Control of the printed formulas of Section 9.3 (d = 3 and d = 5): the difference of the maximal sections near the
# axis against (1/2) r^(2i+2j) gamma.  Evidence only.
import mpmath as mp
mp.mp.dps = 40
N = 26   # order of the power series in y


def mul(a, b):
    c = [mp.mpf(0)] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j, z in enumerate(b):
                if i + j <= N: c[i + j] += x * z
    return c


def add(a, b, s=1): return [x + s * z for x, z in zip(a, b)]
def nat(a): return [(1 - k) * x for k, x in enumerate(a)]            # f - y f'
def ser(d): return [mp.mpf(d.get(k, 0)) for k in range(N + 1)]


def powr(a, e):   # a^e for a[0] > 0
    c = [mp.mpf(0)] * (N + 1); c[0] = a[0] ** e
    for k in range(1, N + 1):
        c[k] = sum((e * j - (k - j)) * a[j] * c[k - j] for j in range(1, k + 1)) / (k * a[0])
    return c


def Xf(a):  # y f + (1-y^2) f'
    d = [(k + 1) * a[k + 1] if k < N else mp.mpf(0) for k in range(N + 1)]
    r = [mp.mpf(0)] * (N + 1)
    for k in range(N + 1):
        r[k] += d[k]
        if k >= 1: r[k] += a[k - 1]
        if k >= 2: r[k] -= d[k - 2]
    return r


def ev(a, y): return mp.polyval(a[::-1], y)


def Mmax(H, r, d):
    m = mp.mpf(d - 2) / 2; kap = mp.pi ** m / mp.gamma(m + 1)
    p = nat(H); X = Xf(H); dX = [(k + 1) * X[k + 1] if k < N else mp.mpf(0) for k in range(N + 1)]
    def vol(s):
        f = lambda t: (1 - r * r * t * t) * ev(p, r * t) ** 2 - (1 - r * r) * (s - ev(X, r * t) / r) ** 2
        R = p[0] / dX[0]
        def newton(t):
            for _ in range(60):
                e = mp.mpf(10) ** -15
                st = f(t) * 2 * e / (f(t + e) - f(t - e)); t -= st
                if abs(st) < mp.mpf(10) ** -34: break
            return t
        tp = newton(R + s / dX[0]); tm = newton(-R + s / dX[0])
        c, h = (tp + tm) / 2, (tp - tm) / 2
        g = lambda th: (f(c + h * mp.sin(th)) / mp.cos(th) ** 2) ** m * ev(dX, r * (c + h * mp.sin(th))) * h * mp.cos(th) ** (2 * m + 1)
        return kap * mp.quad(g, [-mp.pi / 2, 0, mp.pi / 2])
    # maximum: one Newton step chain on a parabola through three points
    s0 = mp.mpf(0); h = mp.mpf(10) ** -5
    for _ in range(4):
        a, b, c = vol(s0 - h), vol(s0), vol(s0 + h)
        s0 -= h * (c - a) / (2 * (c - 2 * b + a))
    return vol(s0), s0


def test(d, i, j, al, be, r):
    E = ser({0: mp.mpf('1.1'), 2: mp.mpf('0.07'), 4: mp.mpf('-0.05'), 6: mp.mpf('0.02')})
    a = ser({2 * i + 1: al, 2 * i + 3: mp.mpf('0.11')}); b = ser({2 * j + 1: be, 2 * j + 3: mp.mpf('-0.07')})
    O1 = [(x + z) / 2 for x, z in zip(a, b)]; O2 = [(z - x) / 2 for x, z in zip(a, b)]
    m = mp.mpf(d - 2) / 2
    # E1^nat from (9.2): even part of p^(d-1) equal; Newton iteration in power series
    def evpow(En, On):
        P = powr(add(En, On), d - 1); return [x if k % 2 == 0 else mp.mpf(0) for k, x in enumerate(P)]
    target = evpow(nat(E), nat(O2)); F = nat(E)
    for _ in range(30):
        cur = evpow(F, nat(O1)); F = add(F, [x / ((d - 1) * E[0] ** (d - 2)) for x in add(target, cur, -1)])
    err = max(abs(x) for x in add(target, evpow(F, nat(O1)), -1))
    E1 = [x / (1 - k) if k % 2 == 0 else mp.mpf(0) for k, x in enumerate(F)]
    H1, H2 = add(E1, O1), add(E, O2)
    rho = E[0]; q = E[0] + 2 * E[2]; kap = mp.pi ** m / mp.gamma(m + 1)
    W = mp.quad(lambda th: rho ** (2 * m - 1) * mp.cos(th) ** (2 * m - 1), [-mp.pi / 2, 0, mp.pi / 2])
    mom = lambda n: (rho / q) ** (2 * n) * mp.beta(n + mp.mpf(1) / 2, m) / mp.beta(mp.mpf(1) / 2, m)
    gam = -2 * kap * m * rho / q * W * (2 * i + 1) * (2 * j + 1) * al * be * (mom(i + j) - mom(i) * mom(j))
    D = Mmax(H1, r, d)[0] - Mmax(H2, r, d)[0]
    return D / (r ** (2 * i + 2 * j) * gam / 2), err


for d in (3, 5):
    for (i, j) in ((1, 1), (1, 2)):
        res = [test(d, i, j, mp.mpf('0.09'), mp.mpf('-0.13'), mp.mpf(r))[0] for r in ('0.1', '0.05')]
        print("d=%d i=%d j=%d: quotient at r=0.1, 0.05: %s %s ; extrapolated %s" %
              (d, i, j, mp.nstr(res[0], 8), mp.nstr(res[1], 8), mp.nstr((4 * res[1] - res[0]) / 3, 8)))
