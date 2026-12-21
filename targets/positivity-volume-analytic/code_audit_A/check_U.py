# Audit check of Section 8 of constructor_A.md (numerical evidence only).
# (a) |U(x)| off the cylinder |x'| < 2, by direct high-precision integration of the entire function E
#     (no contour deformation), n = 3, 4, 5.
# (b) relative volume of {V > 0} in B(0,R), V(x) = U(x + R e_1) - U(R e_1); prediction: ~ R^{1-n}.
import sys
from mpmath import mp, mpf, mpc, exp, pi, cos, sin, sqrt, quad, linspace, log
import mpmath
import numpy as np

mp.dps = 40


def gl(n, dps):
    """Gauss-Legendre nodes on [-1,1] in current precision."""
    xs, ws = np.polynomial.legendre.leggauss(n)
    X, W = [], []
    for x in xs:
        x = mpf(float(x))
        for _ in range(6):
            p0, p1 = mpf(1), x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < mpf(10) ** (-dps + 5):
                break
        p0, p1 = mpf(1), x
        for k in range(2, n + 1):
            p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
        dp = n * (x * p1 - p0) / (x * x - 1)
        X.append(x)
        W.append(2 / ((1 - x * x) * dp * dp))
    return X, W


def composite(a, b, pieces, X, W):
    out = []
    h = (b - a) / pieces
    for j in range(pieces):
        m = a + h * (j + mpf(1) / 2)
        for x, w in zip(X, W):
            out.append((m + h / 2 * x, w * h / 2))
    return out


GX, GW = gl(30, 40)


def E(z, c=None):
    """Entire function: e^{e^z} (inside the half strip bounded by Gamma) + Cauchy integral over Gamma.
    Gamma = boundary of {Re > -L, |Im| < c}, cos c < 0, so e^{e^zeta} is tiny on the rays."""
    y = abs(z.imag)
    if c is None:
        c = mpf('2.2') if abs(y - mpf('2.2')) > abs(y - 4) else mpf(4)
    L = mpf(3)
    inside = (y < c) and (z.real > -L)
    if abs(z.real + L) < mpf('0.4') and y < c + 1:
        L = mpf(5)
        inside = (y < c) and (z.real > -L)
    s = mpc(0)
    # orientation: counterclockwise around the half strip: lower ray left->right, upper ray right->left, left side down
    for (t, w) in composite(-L, mpf(6), 12, GX, GW):
        f = exp(exp(mpc(t, -c)))
        s += w * f / (mpc(t, -c) - z)
        f = exp(exp(mpc(t, c)))
        s -= w * f / (mpc(t, c) - z)
    for (t, w) in composite(-c, c, 4, GX, GW):
        f = exp(exp(mpc(-L, t)))
        s -= mpc(0, 1) * w * f / (mpc(-L, t) - z)
    I = s / (2j * pi)
    return (exp(exp(z)) if inside else 0) - I * (1 if True else 0)


def selftest():
    # E must be independent of the contour (entire function): compare c = 2.2 and c = 4 on both sides
    for z in [mpc(1, 0.3), mpc(1.5, 3.0), mpc(0.5, 5.0), mpc(-1, 1), mpc(2, 1.2), mpc(-6, 0.5)]:
        a, b = E(z, mpf('2.2')), E(z, mpf(4))
        print('  contour independence', mpmath.nstr(z, 4), mpmath.nstr(abs(a - b), 5), ' E=', mpmath.nstr(a, 8),
              ' E-e^{e^z}=', mpmath.nstr(abs(a - exp(exp(z))), 5))


def U(x1, rho, n, pieces):
    """average over S^{n-2} of Re E(x1 + i rho tau), tau = projection; tau = sin(phi), weight cos^{n-3}(phi)."""
    s = mpf(0)
    tot = mpf(0)
    for (p, w) in composite(mpf(0), pi / 2, pieces, GX, GW):
        wt = w * cos(p) ** (n - 3)
        s += wt * E(mpc(x1, rho * sin(p))).real
        tot += wt
    return s / tot


def part_a():
    print('contour independence of E:')
    selftest()
    print('(a) sup of |U| off the cylinder; columns: n, x1, rho, U, |U|/(1+|x|), e^{e^{x1}}')
    for n in (3, 4, 5):
        for x1 in (0, 1, 2, 3, 4):
            for rho in (2, 3, 6):
                pieces = 6 if x1 <= 3 else 14
                u = U(mpf(x1), mpf(rho), n, pieces)
                print('  ', n, x1, rho, mpmath.nstr(u, 8), mpmath.nstr(abs(u) / (1 + sqrt(x1 ** 2 + rho ** 2)), 4),
                      mpmath.nstr(exp(exp(mpf(x1))), 4), flush=True)


def part_b():
    """V>0 test with the main part only: |E - e^{e^z} 1_{|Im z|<c}| = O(1), negligible against e^{e^R}."""
    print('(b) relative volume of {V>0} in B(0,R); columns: n, R, rel. volume, rel.vol*R^{n-1}, max |x\'| of positivity')
    for n in (3, 4):
        for R in (1.5, 2.0, 2.5, 3.0):
            mp.dps = 30 + int(float(np.exp(2 * R)) / 2.3) if R < 2.6 else 210
            X, W = gl(24, mp.dps)
            Rm = mpf(R)
            base = exp(exp(Rm))
            nx, nr = 44, 36
            rmax = 2.0
            vol = 0.0
            mx = 0.0
            for i in range(nx):
                x1 = -R + (i + 0.5) * 2 * R / nx
                pieces = max(3, int(np.exp(x1 + R) / 7))
                for k in range(nr):
                    rho = (k + 0.5) * rmax / nr
                    if x1 * x1 + rho * rho >= R * R:
                        continue
                    s = mpf(0)
                    tot = mpf(0)
                    ey = exp(mpf(x1) + Rm)
                    for (p, w) in composite(mpf(0), pi / 2, pieces, X, W):
                        wt = w * cos(p) ** (n - 3)
                        y = rho * sin(p)
                        s += wt * exp(ey * cos(y)) * cos(ey * sin(y))
                        tot += wt
                    if s / tot - base > 0:
                        vol += (2 * R / nx) * (rmax / nr) * rho ** (n - 2)
                        mx = max(mx, rho)
            # normalisation: |S^{n-2}| * vol / |B_R|
            import math
            sph = 2 * math.pi ** ((n - 1) / 2) / math.gamma((n - 1) / 2)
            ball = math.pi ** (n / 2) / math.gamma(n / 2 + 1) * R ** n
            rel = sph * vol / ball
            print('  ', n, R, '%.5f' % rel, '%.4f' % (rel * R ** (n - 1)), '%.3f' % mx, flush=True)


if __name__ == '__main__':
    if 'a' in sys.argv[1]:
        part_a()
    if 'b' in sys.argv[1]:
        part_b()
