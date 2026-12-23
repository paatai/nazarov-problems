# Curated by Paata Ivanisvili
# Random tests of the elementary inequalities in blind_reconstruction_F1.md. Evidence only; nothing in the proofs uses it.
import numpy as np
from math import factorial

rng = np.random.default_rng(183)


def pairs(m):
    """Random pairs of velocities on many scales, including nearly equal, collinear and very unequal ones."""
    v = rng.normal(size=(m, 3)) * 10 ** rng.uniform(-2, 2, (m, 1))
    w = rng.normal(size=(m, 3)) * 10 ** rng.uniform(-2, 2, (m, 1))
    k = m // 4
    w[:k] = v[:k] * rng.uniform(-1.5, 1.5, (k, 1))
    w[k:2 * k] = v[k:2 * k] + 1e-2 * rng.normal(size=(k, 3))
    return v, w


def geometry(v, w):
    g = np.linalg.norm(v - w, axis=1)
    c = np.linalg.norm(v + w, axis=1) / 2
    r, rs = (v ** 2).sum(1), (w ** 2).sum(1)
    return g, c, r, rs, r + rs, g * c            # W = |g||v+w|/2


print("1. uniform laws of |v'|^2 and of the first component (Kolmogorov distance; 4e5 samples, noise level about 2e-3)")
for _ in range(4):
    v, w = rng.normal(size=3), rng.normal(size=3) * 2
    s = rng.normal(size=(400000, 3)); s /= np.linalg.norm(s, axis=1)[:, None]
    g = np.linalg.norm(v - w); vp = (v + w) / 2 + g * s / 2
    S, W = v @ v + w @ w, g * np.linalg.norm(v + w) / 2
    u1 = np.sort(((vp ** 2).sum(1) - (S / 2 - W)) / (2 * W))
    u2 = np.sort((vp[:, 0] - (v[0] + w[0]) / 2 + g / 2) / g)
    t = (np.arange(len(u1)) + .5) / len(u1)
    print("   %.1e  %.1e" % (abs(u1 - t).max(), abs(u2 - t).max()))

print("2. (1.4): max of B - (-d_n(r) + r_* 1{r>=n/2}), divided by S + n (must be <= 0 up to rounding)")
v, w = pairs(2000000)
g, c, r, rs, S, W = geometry(v, w)
W = np.maximum(W, 1e-14 * S)
hi, lo = np.maximum(r, rs), np.minimum(r, rs)
n = S * 10 ** rng.uniform(-1.5, .5, len(S))
pos = lambda y: np.maximum(y, 0)
B = (pos(S / 2 + W - n) ** 2 - pos(S / 2 - W - n) ** 2) / (2 * W) - pos(r - n) - pos(rs - n)
d = n * pos(1 - n / hi)
print("   %.2e" % ((B + d - lo * (hi >= n / 2)) / (S + n)).max())

print("3. (4.1), (4.2): max of (left - right)/(1 + |right|), for n = 2, 3, 5, 10, 25 (must be <= 0 up to rounding)")
for N in (2, 3, 5, 10, 25):
    z = 10 ** rng.uniform(-2, 1.5, len(S))
    z1, z2 = z * r / S, z * rs / S
    q = W / S * z
    p = lambda y, k0=1: sum(y ** k / factorial(k) for k in range(k0, N + 1))
    # mean of p over [z/2-q, z/2+q] by Gauss-Legendre (exact for the degree N)
    x, wt = np.polynomial.legendre.leggauss(N // 2 + 1)
    mean = sum(wt[i] / 2 * p(z / 2 + q * x[i]) for i in range(len(x)))
    pr = p(z1) * p(z2) / z
    R1 = sum((z1 ** k + z2 ** k) / factorial(k + 1) for k in range(1, N + 1)) + pr
    R2 = -(p(z1, 2) + p(z2, 2)) / 3 + 2 * pr
    L2 = 2 * mean - p(z1) - p(z2)
    print("   n=%2d  %.2e  %.2e" % (N, ((mean - R1) / (1 + R1)).max(), ((L2 - R2) / (1 + p(z1) + p(z2) + pr)).max()))

print("4. E[1/|v'|] max(|v+v_*|/2,|g|/2) (must be 1), and the maximum of |g|^(3/2) E|v'|^(-3/2) (bounded)")
A, D = abs(c - g / 2), c + g / 2                 # |v'| is between A and D, |v'|^2 uniform
W0 = (D ** 2 - A ** 2) / 2
e1 = (D - A) / W0
e2 = 2 * (np.sqrt(D) - np.sqrt(A)) / W0
ok = W0 > 1e-8 * S
print("   min %.6f max %.6f ;  %.4f" % ((e1 * np.maximum(c, g / 2))[ok].min(), (e1 * np.maximum(c, g / 2))[ok].max(), (g ** 1.5 * e2)[ok].max()))

print("5. |g| E[|xi'|^(-1/2)|v'|^(-1/2)] for |g|=2 and many centres of the sphere (Monte Carlo; bounded)")
s = rng.normal(size=(400000, 3)); s /= np.linalg.norm(s, axis=1)[:, None]
best = 0
for a in (0, .3, .7, .9, .99, 1, 1.01, 1.1, 1.5, 3):
    for th in np.linspace(0, np.pi / 2, 7):
        p = s + a * np.array([np.cos(th), np.sin(th), 0])
        best = max(best, 2 * np.mean(abs(p[:, 0]) ** -.5 * np.linalg.norm(p, axis=1) ** -.5))
print("   max %.3f" % best)

print("6. P(|v'|<=s) |g|^2/(4 s^2) (must be <= 1)")
s = np.maximum(A, 1e-12) * 10 ** rng.uniform(0, 1, len(A))
P = np.clip((s ** 2 - A ** 2) / (2 * W0 + 1e-300), 0, 1)
print("   max %.4f" % (P * g ** 2 / (4 * s ** 2))[ok].max())

print("7. Lemma 11: D(f)/(rho log rho) for f = concentrated Gaussian with mass rho, energy of order 1, plus a unit Maxwellian")
for rho in (1e1, 1e2, 1e3, 1e4, 1e6, 1e8):
    m = 2000000
    tau = 1 / rho                                 # variance of the concentrated part
    G = lambda y, t: np.exp(-(y ** 2).sum(1) / (2 * t)) / (2 * np.pi * t) ** 1.5
    logf = lambda y: np.logaddexp(np.log(rho) - (y ** 2).sum(1) / (2 * tau) - 1.5 * np.log(2 * np.pi * tau),
                                  -((y - np.array([1, 0, 0])) ** 2).sum(1) / 2 - 1.5 * np.log(2 * np.pi))
    # stratified: pairs (concentrated, unit), (unit, unit); (concentrated, concentrated)
    con, uni = lambda: rng.normal(size=(m, 3)) * tau ** .5, lambda: rng.normal(size=(m, 3)) + np.array([1, 0, 0])
    tot = 0
    for wgt, a, b in ((2 * rho, con(), uni()), (1, uni(), uni()), (rho ** 2, con(), con())):
        s = rng.normal(size=(m, 3)); s /= np.linalg.norm(s, axis=1)[:, None]
        gg = np.linalg.norm(a - b, axis=1)
        a1 = (a + b) / 2 + gg[:, None] * s / 2; b1 = (a + b) / 2 - gg[:, None] * s / 2
        tot += wgt * np.mean(gg * (logf(a) + logf(b) - logf(a1) - logf(b1))) / 2
    print("   rho=%.0e   %.4f" % (rho, tot / (rho * np.log(rho))))

print("8. (1.3) as an inequality for measures: 20000 random discrete measures with rho >= 1, m_2 = C_2, n >= 8 C_2")
worst = -np.inf
for _ in range(20000):
    k = rng.integers(2, 25)
    y = rng.normal(size=(k, 3)) * 10 ** rng.uniform(-1.5, 1.5, (k, 1))
    wt = 10 ** rng.uniform(-3, 0, k)
    m2 = (wt * (y ** 2).sum(1)).sum()
    C2 = 10 ** rng.uniform(0, 1); y *= (C2 / m2) ** .5                       # now m_2 = C_2
    rho = wt.sum()
    if rho < 1:                                                              # add particles at rest
        y = np.vstack([y, np.zeros(3)]); wt = np.append(wt, 1 - rho + rng.uniform(0, 1)); rho = wt.sum()
    n = 8 * C2 * 10 ** rng.uniform(0, 1.5)
    i, j = np.triu_indices(len(wt), 1)
    g, c, r, rs, S, W = geometry(y[i], y[j]); W = np.maximum(W, 1e-14 * (S + 1e-300))
    B = (pos(S / 2 + W - n) ** 2 - pos(S / 2 - W - n) ** 2) / (2 * W) - pos(r - n) - pos(rs - n)
    lhs = (wt[i] * wt[j] * g * B).sum()                                      # = (1/2) sum over ordered pairs
    R = (y ** 2).sum(1); s = np.sqrt(R)
    dn = np.where(R > n, n * (1 - n / np.maximum(R, n)), 0)
    rhs = -rho / 4 * (wt * s * dn).sum() + 2 * C2 * (wt * s)[R >= n / 2].sum()
    worst = max(worst, (lhs - rhs) / (1e-12 + (wt * s * np.maximum(R, 1)).sum()))
print("   max of (left - right)/m_3: %.2e (must be <= 0 up to rounding)" % worst)

print("9. (8.2): spheres of radius 1 (|g| = 2), centre at distance c, |c-1| <= s, caps |v'| <= s (quadrature; s^(1/3) is the claimed rate)")
z = (np.arange(4000) + .5) / 4000
ph = (np.arange(720) + .5) / 720 * 2 * np.pi
for s in (.2, .1, .03, .01, .003):
    b1 = b2 = 0
    for c in 1 + s * np.array([-1, -.7, -.3, -.1, 0, .1, .3, .7, 1]) * .999:
        lo2, hi2 = (c - 1) ** 2, s ** 2
        q = np.sqrt(lo2 + (hi2 - lo2) * z ** 2)                              # |v'|, quadrature in the uniform variable |v'|^2
        wq = (hi2 - lo2) * 2 * z / 4000 / (4 * c)
        b1 = max(b1, 2 * (wq / q).sum())
        ax = (q ** 2 + c ** 2 - 1) / (2 * c)                                 # component of v' along the direction of the centre
        tr = np.sqrt(np.maximum(q ** 2 - ax ** 2, 0))
        for th in np.linspace(0, np.pi / 2, 9):
            x1 = np.cos(th) * ax[:, None] + np.sin(th) * tr[:, None] * np.cos(ph)[None, :]
            b2 = max(b2, 2 * (wq / np.sqrt(q) * (abs(x1) ** -.5).mean(1)).sum())
    print("   s=%.3f   |g|E[1/|v'|; cap]/s = %.3f    |g|E[|xi'|^(-1/2)|v'|^(-1/2); cap]/s^(1/3) = %.3f" % (s, b1 / s, b2 / s ** (1 / 3)))
