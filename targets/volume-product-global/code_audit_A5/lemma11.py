# Curated by Paata Ivanisvili
"""Audit of constructor_A5.md, Section 2 (floating point, no proof depends on it).

Lemma 11 is stated for solutions; there are no solutions to test besides ellipsoids. But the proof uses the
equation only through (i) s = c1*a^(n+1), (ii) alpha_2 = 0 and ||alpha|| <= 3Y/(n+1). So for an ARBITRARY smooth
body K we DEFINE a = (s/c1)^(1/(n+1)), E a = 1, and test the inequalities before (ii) is inserted:
 (2.3) D' = Lap h + (n-1)h - (n-1) b1 a^p >= 0,  b1 <= 1,  D(S) = (n-1)(1-b1 E a^p) <= Lam
 (a)   Y <= W(|eta|+|d|)
 (b)   G-(n-1)|eta|^2 <= e D(S) - (n-1) b1 E[eta(a^p-1)]      (e = 1-1/R)
 (c')  -(n-1)b1 E[eta(a^p-1)] <= -(n+1) b1 E[eta alpha] + e (n+1)/(n-1) Wa^(2-p) |alpha|^2
 (d')  Lam <= n R x/(1-R tau) + (n+1)E[eta alpha] + n(n+1)/2 Wa^(n-1) E[h alpha^2]
 (e)   R^(-3/2) x <= R G + I,  I = -E<grad d, grad eta>
 (f')  I <= tau Lam + (n+1) Wa^(p-1) E[d|alpha|] + (n-1)|d||eta|
with Wa = max(max a, 1/min a) in the place of W. Bodies of revolution in R^n; b = angle to the axis.
"""
import numpy as np
from scipy.special import eval_gegenbauer

rng = np.random.default_rng(5)
N = 40001
b = np.linspace(0, np.pi, N)


def gegen(n, k, t):
    lam = (n - 2) / 2
    c = eval_gegenbauer(k, lam, 1.0)
    P = eval_gegenbauer(k, lam, t) / c
    P1 = 2 * lam * eval_gegenbauer(k - 1, lam + 1, t) / c
    P2 = 4 * lam * (lam + 1) * eval_gegenbauer(k - 2, lam + 2, t) / c if k >= 2 else 0 * t
    return P, P1, P2


def one(n, amp):
    t, st = np.cos(b), np.sin(b)
    w = st**(n - 2)
    w /= w.sum()
    E = lambda f: float((w * f).sum())
    h = np.ones(N)
    h1 = np.zeros(N)
    h2 = np.zeros(N)
    for k in (2, 4, 6, 8, 12):
        P, P1, P2 = gegen(n, k, t)
        c = rng.standard_normal() * amp / np.sqrt(E(P**2)) / k**1.5 / n
        h += c * P
        h1 += c * (-st * P1)
        h2 += c * (st**2 * P2 - t * P1)
    r1 = h2 + h
    with np.errstate(all="ignore"):
        r2 = h1 * t / st + h
    r2[0], r2[-1] = r1[0], r1[-1]
    if min(r1.min(), r2.min()) <= 0:
        return None
    m = E(h)
    h, h1, h2, r1, r2 = h / m, h1 / m, h2 / m, r1 / m, r2 / m
    s = r1 * r2**(n - 2)
    ang = b + np.arctan2(h1, h)
    rho = np.interp(b, ang, np.hypot(h, h1))
    eta = h - 1
    d = np.log(h / rho)
    d1 = np.gradient(d, b)
    R = h.max() / h.min()
    tau, W, e = np.log(R), R**(n - 1), 1 - 1 / R
    if R * tau >= 1:
        return None
    a = s**(1 / (n + 1))
    k0 = E(a)
    a = a / k0
    c1 = k0**(n + 1)
    b1 = c1**(1 / (n - 1))
    al = a - 1
    Wa = max(a.max(), 1 / a.min())
    p = (n + 1) / (n - 1)
    G, x = E(h1**2), E(d)
    lap = r1 + (n - 2) * r2 - (n - 1) * b1 * a**p
    DS = (n - 1) * (1 - b1 * E(a**p))
    Lam = (n - 1) * (1 - b1)
    r = rho**(n - 1)
    Y = np.sqrt(E(r**2) / E(r)**2 - 1) / (n - 1)
    nn = lambda f: np.sqrt(E(f * f))
    inner = -(n - 1) * b1 * E(eta * (a**p - 1))
    I = -E(d1 * h1)
    tol = 1e-7 * G
    res = {
        "E hs=E rho^n (rel)": abs(E(h * s) / E(rho**n) - 1) < 1e-5,
        "2.3": lap.min() > -1e-9 and b1 <= 1 + 1e-12 and 0 <= DS + 1e-12 and DS <= Lam + 1e-12,
        "a": Y <= W * (nn(eta) + nn(d)) + 1e-12,
        "b": G - (n - 1) * nn(eta)**2 <= e * DS + inner + tol,
        "c": inner <= -(n + 1) * b1 * E(eta * al) + e * (n + 1) / (n - 1) * Wa**(2 - p) * nn(al)**2 + tol,
        "d": Lam <= n * R * x / (1 - R * tau) + (n + 1) * E(eta * al) + n * (n + 1) / 2 * Wa**(n - 1) * E(h * al**2) + 1e-6 * n * G,
        "e": R**-1.5 * x <= R * G + I + 1e-6 * G,
        "f": I <= tau * Lam + (n + 1) * Wa**(p - 1) * E(d * abs(al)) + (n - 1) * nn(d) * nn(eta) + 1e-6 * G,
        "2.4": nn(eta)**2 <= G / (2 * n) * (1 + 1e-9) and nn(d)**2 <= tau * x + 1e-15,
    }
    return R, res, x / G, DS / (n * x)


if __name__ == "__main__":
    for n in (3, 4, 5, 8, 20):
        cnt = 0
        Rmax = 0
        xs = []
        ms = []
        for amp in (0.02, 0.1, 0.3, 1.0):
            for _ in range(60):
                o = one(n, amp)
                if o is None:
                    continue
                bad = [k for k, v in o[1].items() if not v]
                assert not bad, (n, amp, o[0], bad)
                cnt += 1
                Rmax = max(Rmax, o[0])
                xs.append(o[2])
                ms.append(o[3])
        print("n=%2d: %3d bodies, R up to %.3f, all inequalities hold; E d/G in [%.3f, %.3f]; D(S)/(n E d) in [%.3f, %.3f]"
              % (n, cnt, Rmax, min(xs), max(xs), min(ms), max(ms)))
