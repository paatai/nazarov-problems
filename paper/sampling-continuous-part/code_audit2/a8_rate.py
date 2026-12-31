# Curated by Paata Ivanisvili
# Test of the sentence on the exact exponential rate in Section 6(a):
# sup |F(x)|^2 over int_{R\E}|F|^2 <= 1, spectrum in an interval of length b, is K_b(x,x) = b + v^T (1-A)^{-1} v,
# where A is the sinc kernel on E and v the kernel function of x.  Then log K_b(x,x) / (2 pi b) -> u_E(x).
from mpmath import mp, mpf, sqrt, sin, cos, pi, log, quad, linspace, acos
import numpy as np

mp.dps = 60


def gauss(n):
    x0, _ = np.polynomial.legendre.leggauss(n)
    X, W = [], []
    for t in x0:
        x = mpf(float(t))
        for _ in range(5):
            p0, p1 = mpf(1), x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            x -= p1 / dp
        p0, p1 = mpf(1), x
        for k in range(2, n + 1):
            p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
        dp = n * (x * p1 - p0) / (x * x - 1)
        X.append(x); W.append(2 / ((1 - x * x) * dp * dp))
    return X, W


GX, GW = gauss(56)
al, be = mpf('0.04'), mpf('0.54')
nod = [((al + be) / 2 + (be - al) / 2 * s, (be - al) / 2 * w) for s, w in zip(GX, GW)]


def K(b, x):
    """E is symmetric: split into even and odd functions, two matrices of half the size"""
    k = lambda d: b if d == 0 else sin(pi * b * d) / (pi * d)
    tot = b
    n = len(nod)
    for sg in (1, -1):
        A = mp.matrix(n, n)
        for i in range(n):
            for j in range(i, n):
                val = -sqrt(nod[i][1] * nod[j][1]) * (k(nod[i][0] - nod[j][0]) + sg * k(nod[i][0] + nod[j][0]))
                A[i, j] = val; A[j, i] = val
            A[i, i] += 1
        v = mp.matrix([sqrt(w) * (k(x - y) + sg * k(x + y)) for y, w in nod])
        s = mp.lu_solve(A, v)
        tot += (v.T * s)[0] / 2
    return tot


def J(f, p0, p1):
    m, h = (al ** 2 + be ** 2) / 2, (be ** 2 - al ** 2) / 2
    s0, s1 = acos((m - p0 ** 2) / h), acos((m - p1 ** 2) / h)
    return quad(lambda s: f(sqrt(m - h * cos(s))) / (2 * sqrt(m - h * cos(s))), linspace(s0, s1, 4))


c2 = J(lambda t: t * t, al, be) / J(lambda t: mpf(1), al, be)
uE = lambda x: J(lambda t: c2 - t * t, al, x)


def v(x):
    q = (x + al) * (x - be) / ((x + be) * (x - al))
    s = sqrt(abs(q)); return 2 * (be - al) * s / (1 + s * s)


bs = [6, 12, 18, 24, 30]
for x in (mpf('0.1'), mpf('0.27'), mpf('0.5')):
    L = [log(K(mpf(b), x)) for b in bs]
    print("x=%s u_E=%s v=%s | log K/(2 pi b): %s | slopes: %s" % (
        mp.nstr(x, 3), mp.nstr(uE(x), 7), mp.nstr(v(x), 7),
        ", ".join("b=%d %s" % (b, mp.nstr(l / (2 * pi * b), 6)) for b, l in zip(bs, L)),
        ", ".join(mp.nstr((L[i + 1] - L[i]) / (2 * pi * 6), 6) for i in range(len(bs) - 1))), flush=True)
