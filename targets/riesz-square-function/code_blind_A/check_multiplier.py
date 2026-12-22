"""Independent check of Theorem 2(b), step "multiplier".

F(t,u) = (pq)^s B_0(y,z),  p=|y|=e^{t/2}, q=|z|=e^{-t/2}, u=cos angle(y,z).
lambda_l(tau) = int_R e^{i tau t} int_{S^{d-1}} F(t,<w,e>) P_l(<w,e>) dw dt   (P_l(1)=1)
is computed by brute-force quadrature (Duffy splitting at the singular point t=0,u=1)
and compared with 2 C tau Im k_l(tau), C = pi^{d/2} Gamma((d-s+1)/2)/Gamma((s-1)/2).
"""
import sys
from mpmath import mp, mpf, mpc, gamma, pi, cosh, sinh, cos, sin, exp, sqrt, gegenbauer, quad
import numpy as np
mp.dps = 34

def gl(n):
    # Gauss-Legendre nodes on [0,1] in mp precision (Newton from numpy start)
    x, _ = np.polynomial.legendre.leggauss(n)
    xs, ws = [], []
    for x0 in x:
        z = mpf(float(x0))
        for _ in range(4):
            p0, p1 = mpf(1), z
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * z * p1 - (k - 1) * p0) / k
            dp = n * (z * p1 - p0) / (z * z - 1)
            z = z - p1 / dp
        xs.append((z + 1) / 2)
        ws.append(1 / ((1 - z * z) * dp * dp))
    return xs, ws

def B0(p, q, u, s):
    """B_x(y,z) for x=0 from the definition in the statement."""
    r2 = p * p + q * q - 2 * p * q * u
    r = sqrt(r2)
    KK = (p * p - p * q * u) / (p ** (s + 1) * r ** (s + 1)) + (q * q - p * q * u) / (q ** (s + 1) * r ** (s + 1))
    return (p ** (-s - 1) * (r ** (1 - s) - q ** (1 - s)) + q ** (-s - 1) * (r ** (1 - s) - p ** (1 - s))
            + (s - 1) * KK)

def P(l, d, u):
    if d == 2:
        return cos(l * mp.acos(u))
    a = mpf(d) / 2 - 1
    return gegenbauer(l, a, u) / gegenbauer(l, a, 1)

def brute(d, s, ls, taus, n=44):
    s = mpf(s)
    area = 2 * pi ** (mpf(d - 1) / 2) / gamma(mpf(d - 1) / 2) if d > 2 else mpf(2)
    xs, ws = gl(n)
    pts = []   # (t, theta, weight)
    # square [0,pi]^2 by two Duffy triangles, rho = pi v^2 to soften the power
    for v, wv in zip(xs, ws):
        rho = pi * v ** 2
        jac = 2 * pi * v
        for w, ww in zip(xs, ws):
            pts.append((rho, rho * w, wv * ww * jac * rho))
            pts.append((rho * w, rho, wv * ww * jac * rho))
    # tail pi<t<T, T = 28
    edges = [pi, mpf(5), mpf(8), mpf(12), mpf(18), mpf(28)]
    m = 20
    x2, w2 = gl(m)
    for a, b in zip(edges[:-1], edges[1:]):
        for v, wv in zip(x2, w2):
            for w, ww in zip(x2, w2):
                pts.append((a + (b - a) * v, pi * w, (b - a) * wv * pi * ww))
    res = {(l, tau): mpf(0) for l in ls for tau in taus}
    for t, th, wt in pts:
        u = cos(th)
        p, q = exp(t / 2), exp(-t / 2)
        val = B0(p, q, u, s) * sin(th) ** (d - 2) * wt * 2 * area   # factor 2: t -> -t symmetry
        cs = [cos(tau * t) for tau in taus]
        for l in ls:
            v = val * P(l, d, u)
            for tau, c in zip(taus, cs):
                res[(l, tau)] += v * c
    return res

def k(l, tau, s, d):
    i = mpc(0, 1)
    s = mpf(s)
    return (gamma((l + s + i * tau) / 2) * gamma((l - 1 - i * tau) / 2)
            / (gamma((l + d - s - i * tau) / 2) * gamma((l + d + 1 + i * tau) / 2)))

if __name__ == "__main__":
    ls = [0, 1, 2, 3, 6]
    taus = [mpf("0.3"), mpf(1), mpf("2.7")]
    worst = 0
    for d, s in [(3, "1.5"), (4, "2"), (5, "2.5"), (3, "2.4"), (2, "1.3"), (6, "3")]:
        res = brute(d, s, ls, taus)
        C = pi ** (mpf(d) / 2) * gamma((d - mpf(s) + 1) / 2) / gamma((mpf(s) - 1) / 2)
        for l in ls:
            for tau in taus:
                ex = 2 * C * tau * k(l, tau, s, d).imag
                num = res[(l, tau)]
                rel = abs(num / ex - 1)
                worst = max(worst, rel)
                print(f"d={d} s={s} l={l} tau={float(tau):.2f}  brute={mp.nstr(num,13):>20}  2C tau Im k_l={mp.nstr(ex,13):>20}  rel.err={float(rel):.1e}")
        sys.stdout.flush()
    print("worst relative error", float(worst))
