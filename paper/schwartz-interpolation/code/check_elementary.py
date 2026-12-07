"""Numerical checks of the elementary inequalities and constant bookkeeping in main.tex.

Evidence only: every statement checked here is proved in the paper.  Single-threaded,
runs in a few seconds:  python3 check_elementary.py > check_elementary.txt
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import math
import numpy as np
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(20261207)
RESULTS = []


def report(name, ok, detail=""):
    RESULTS.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))


def jp(x):
    return np.sqrt(1.0 + np.asarray(x, dtype=float) ** 2)


# (1.4) Peetre's inequality and (1.5).
x = rng.uniform(-50, 50, 200000)
y = rng.uniform(-50, 50, 200000)
r = rng.uniform(0, 6, 200000)
lhs = jp(x) ** (2 * r)
rhs = 2.0**r * jp(x - y) ** (2 * r) * jp(y) ** (2 * r)
report("(1.4) Peetre <x>^{2r} <= 2^r <x-y>^{2r} <y>^{2r}", np.all(lhs <= rhs * (1 + 1e-12)),
       f"max ratio {np.max(lhs / rhs):.6f}")
a1 = 1 + np.abs(x) ** (2 * r)
a2 = 2 * jp(x) ** (2 * r)
a3 = 2.0 ** (r + 1) * (1 + np.abs(x) ** (2 * r))
report("(1.5) 1+|x|^{2r} <= 2<x>^{2r} <= 2^{r+1}(1+|x|^{2r})",
       np.all(a1 <= a2 * (1 + 1e-12)) and np.all(a2 <= a3 * (1 + 1e-12)))


# Lemma 2.6: (1/2) sum min(w0, tau^2 w1)|y|^2 <= K^2 <= 2 sum min(...)|y|^2.
def K_functional(yv, w0, w1, tau):
    # Pareto-optimal splittings minimize |y-a1|_{w0}^2 + lam |a1|_{w1}^2, i.e. a1 = w0 y/(w0+lam w1).
    def obj(loglam):
        lam = math.exp(loglam)
        a1v = w0 * yv / (w0 + lam * w1)
        return math.sqrt(np.sum(w0 * (yv - a1v) ** 2)) + tau * math.sqrt(np.sum(w1 * a1v**2))
    grid = np.linspace(-60, 60, 2401)
    vals = [obj(g) for g in grid]
    i = int(np.argmin(vals))
    res = minimize_scalar(obj, bounds=(grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]),
                          method="bounded", options={"xatol": 1e-12})
    endpoints = [math.sqrt(np.sum(w0 * yv**2)), tau * math.sqrt(np.sum(w1 * yv**2))]
    return min(min(vals), res.fun, *endpoints)


worst_lo, worst_hi = np.inf, 0.0
for _ in range(300):
    n = int(rng.integers(1, 12))
    w0 = np.exp(rng.uniform(-3, 3, n))
    w1 = w0 * np.exp(rng.uniform(0, 8, n))
    yv = rng.normal(size=n)
    tau = math.exp(rng.uniform(-6, 6))
    K2 = K_functional(yv, w0, w1, tau) ** 2
    S = np.sum(np.minimum(w0, tau**2 * w1) * yv**2)
    worst_lo = min(worst_lo, K2 / S)
    worst_hi = max(worst_hi, K2 / S)
report("Lemma 2.6 two-sided bound for the sequence K-functional",
       worst_lo >= 0.5 - 1e-9 and worst_hi <= 2 + 1e-9, f"K^2/sum in [{worst_lo:.4f}, {worst_hi:.4f}]")

# Lemma 6.1(a): omega(x) <= 2^{r1} <x-y>^{2 r1} omega(y) for omega = min(<x>^{2r0}, c <x>^{2r1}).
ok = True
for _ in range(2000):
    r0 = rng.uniform(0, 5)
    r1v = r0 + rng.uniform(0, 5)
    c = math.exp(rng.uniform(-10, 10))
    xs = rng.uniform(-100, 100, 200)
    ys = rng.uniform(-100, 100, 200)
    om = lambda t: np.minimum(jp(t) ** (2 * r0), c * jp(t) ** (2 * r1v))
    ok &= bool(np.all(om(xs) <= 2.0**r1v * jp(xs - ys) ** (2 * r1v) * om(ys) * (1 + 1e-12)))
report("Lemma 6.1(a) moderate weight min(<x>^{2r0}, c<x>^{2r1})", ok)


# Definition 5.1, Lemma 5.2 and Lemma 7.1: the convex model Phi_tau.
def make_phi(theta0, theta1, tau):
    ts = tau ** (-2.0 / (theta1 - theta0))

    def psi(s):
        s = np.asarray(s, dtype=float)
        return np.where(s <= 1, s**theta1, theta1 / theta0 * s**theta0 - theta1 / theta0 + 1)

    def dpsi(s):
        s = np.asarray(s, dtype=float)
        return np.where(s <= 1, theta1 * s ** (theta1 - 1), theta1 * s ** (theta0 - 1))

    phi = lambda t: ts**theta0 * psi(np.asarray(t) / ts)
    dphi = lambda t: ts ** (theta0 - 1) * dpsi(np.asarray(t) / ts)
    return phi, dphi, ts


ok_bounds = ok_cvx = ok_mono = ok_c1 = ok_P = True
worst = 1.0
for _ in range(400):
    theta0 = rng.uniform(1, 6)
    theta1 = theta0 + rng.uniform(0.05, 8)
    tau = math.exp(rng.uniform(-8, 8))
    phi, dphi, ts = make_phi(theta0, theta1, tau)
    t = ts * np.exp(np.linspace(-12, 12, 4001))
    m = np.minimum(t**theta0, tau**2 * t**theta1)
    ratio = phi(t) / m
    ok_bounds &= bool(np.all(ratio >= 1 - 1e-9) and np.all(ratio <= theta1 / theta0 * (1 + 1e-9)))
    worst = max(worst, float(np.max(ratio) / (theta1 / theta0)))
    d = dphi(t)
    ok_cvx &= bool(np.all(np.diff(d) >= -1e-9 * np.abs(d[1:])))
    g = phi(t) / t**theta1
    ok_mono &= bool(np.all(np.diff(g) <= 1e-9 * g[:-1]))
    ok_c1 &= abs(dphi(ts * (1 - 1e-12)) - dphi(ts * (1 + 1e-12))) <= 1e-6 * abs(dphi(ts))
    tt = ts * np.exp(rng.uniform(-10, 10, 50))
    cc = np.exp(rng.uniform(0, 4, 50))
    ok_P &= bool(np.all(phi(cc * tt) <= cc**theta1 * phi(tt) * (1 + 1e-9)))  # (P1)
    ok_P &= bool(np.all(phi(cc * tt) >= cc * phi(tt) * (1 - 1e-9)))  # (P2)
    ok_P &= bool(np.all(tt * dphi(tt) <= theta1 * phi(tt) * (1 + 1e-9)))  # (P3)
report("Lemma 7.1 (7.1): min(t^th0, tau^2 t^th1) <= Phi_tau <= (th1/th0) min(...)", ok_bounds,
       f"max of ratio/(th1/th0) = {worst:.6f}")
report("Lemma 7.1: Phi_tau convex (derivative non-decreasing)", ok_cvx)
report("Lemma 7.1: t^{-th1} Phi_tau(t) non-increasing", ok_mono)
report("Lemma 7.1: Phi_tau is C^1 at t_*", bool(ok_c1))
report("Lemma 5.2 (P1)-(P3) for Phi_tau in C_{th1}", ok_P)

# The weights of [KNS, Sec. 6.1]: t^theta on [0,T], tangent line beyond; also in C_theta.
ok = True
for _ in range(300):
    th = rng.uniform(1, 6)
    T = math.exp(rng.uniform(-5, 5))
    phiT = lambda t: np.where(t <= T, t**th, T**th + th * T ** (th - 1) * (t - T))
    t = T * np.exp(np.linspace(-10, 10, 2001))
    g = phiT(t) / t**th
    ok &= bool(np.all(np.diff(g) <= 1e-9 * g[:-1]))
    tt = T * np.exp(rng.uniform(-8, 8, 50))
    cc = np.exp(rng.uniform(0, 4, 50))
    ok &= bool(np.all(phiT(cc * tt) <= cc**th * phiT(tt) * (1 + 1e-9)))
    ok &= bool(np.all(phiT(cc * tt) >= cc * phiT(tt) * (1 - 1e-9)))
report("Def. 5.1 example: the KNS weights Phi_T belong to C_theta ((P1), (P2), monotone ratio)", ok)

# (5.3): 2 alpha sigma^3 = 1 - eps and sigma > 1 for alpha in (0, 1/2).
al = rng.uniform(1e-6, 0.5 - 1e-6, 100000)
eps = (1 - 2 * al) / 2
sig = ((1 + 2 * al) / (4 * al)) ** (1 / 3)
report("(5.3) 2*alpha*sigma^3 = 1 - eps, sigma > 1, 0 < eps < 1/2",
       np.allclose(2 * al * sig**3, 1 - eps, rtol=1e-12) and np.all(sig > 1) and np.all((eps > 0) & (eps < 0.5)))

# Theorem 5.4, Step 1(i) and the small-|upsilon| case of Step 1(ii).
ok1 = ok2 = True
for _ in range(500):
    p = rng.uniform(2, 8)
    a = p - 1
    sigma = 1 + rng.uniform(1e-3, 1)
    K = 2.0
    while (K / (K - 1)) ** a > sigma:
        K *= 1.5
    for c_exp in (a, 1 / a):
        W = lambda t: np.maximum(K, np.abs(t)) ** c_exp
        xs = rng.uniform(-10 * K, 10 * K, 2000)
        ys = xs + rng.uniform(-1, 1, 2000)
        ok1 &= bool(np.all(W(xs) <= sigma * W(ys) * (1 + 1e-12)))
    eps = rng.uniform(0, 0.5)
    h = (1 - eps) / (2 * sigma**2 * K**a)
    xs = rng.uniform(-(K + 1), K + 1, 2000)
    i = np.floor(xs / h)
    ok2 &= h < 1 and bool(np.all((i * h > -K - 2) & ((i + 1) * h < K + 2))) and K + 2 <= 2 * K + 1
report("Thm 5.4 Step 1(i): |x-y| <= 1 implies W(x) <= sigma W(y) under (K2)", ok1)
report("Thm 5.4 Step 1(ii): grid points i h_a, (i+1) h_a lie in (-K-2, K+2)", ok2)

# Theorem 6.2: facts (B1)-(B4) and the constant C_3 (all weights compared through their logarithms).
okB = okC = True
TOL = 1e-9
for _ in range(500):
    p = rng.uniform(1.05, 8)
    q = p / (p - 1)
    k0 = rng.uniform(0.05, 4)
    m = k0 + rng.uniform(0.05, 4)
    delta = m - k0
    ltau0 = -max(p, q) * delta / 2 * math.log(2)
    ltau = ltau0 - rng.uniform(1e-6, 8)
    R = math.sqrt(math.expm1(-2 * ltau / (p * delta)))
    rho = math.sqrt(math.expm1(-2 * ltau / (q * delta)))
    lj = lambda t: 0.5 * np.log1p(np.asarray(t, dtype=float) ** 2)  # log <t>
    lW0 = lambda t: 2 * p * k0 * lj(t)
    lW1 = lambda t: 2 * p * m * lj(t)
    lV0 = lambda t: 2 * q * k0 * lj(t)
    lV1 = lambda t: 2 * q * m * lj(t)
    lWt = lambda t: np.minimum(lW0(t), 2 * ltau + lW1(t))
    lVt = lambda t: np.minimum(lV0(t), 2 * ltau + lV1(t))
    okB &= R > 1 and rho > 1
    xs = R * np.exp(rng.uniform(-5, 5, 400))
    xs = xs[np.abs(xs - R) > 1e-6 * R]
    okB &= bool(np.all((2 * ltau + lW1(xs) <= lW0(xs)) == (xs <= R)))               # (B1)
    okB &= abs(lW0(R) - lV0(rho)) <= 1e-8 * max(1.0, abs(lW0(R)))                    # (B2)
    xs = rng.uniform(-2 * R, 2 * R, 400)
    okB &= bool(np.all(2 * ltau + lW1(xs) <= p * delta * math.log(4) + lWt(xs) + TOL))  # (B3)
    zs = rng.uniform(-2 * rho, 2 * rho, 400)
    okB &= bool(np.all(2 * ltau + lV1(zs) <= q * delta * math.log(4) + lVt(zs) + TOL))
    okB &= bool(np.all(lWt(rng.uniform(-1e3, 1e3, 400)) >= 2 * ltau - TOL))          # (B4)
    okB &= lW0(2 * R) <= p * k0 * math.log(4) + lW0(R) + TOL
    okB &= lV0(4 * rho) <= q * k0 * math.log(16) + lV0(rho) + TOL
    n = math.ceil(p * delta + q * k0 + 1)
    lcn = math.log(rng.uniform(0.1, 10))
    lR, lrho = math.log(R), math.log(rho)
    lstep = (2 * lcn + n * math.log(4) + math.log(4 * rho) + (q * k0 + 1) * math.log(2)
             + (2 * q * k0 - 2 * n + 1) * math.log(4 * rho) + (2 - 2 * n) * lR
             + p * delta * math.log(2) + 2 * p * delta * lR)
    lC3 = (2 * lcn + (n + 1) * math.log(4) + (q * k0 + 1 + p * delta) * math.log(2)
           + (2 * q * k0 - 2 * n + 1) * math.log(4))
    okC &= abs(lstep - (lC3 + (2 - 2 * n + 2 * p * delta) * lR + (2 * q * k0 - 2 * n + 2) * lrho)) <= 1e-9 * max(1, abs(lstep))
    okC &= (2 - 2 * n + 2 * p * delta <= 1e-12) and (2 * q * k0 - 2 * n + 2 <= 1e-12) and (2 * n - 2 * q * k0 - 1 >= 1)
report("Thm 6.2: (B1)-(B4) and R, rho > 1 for tau < tau_0", okB)
report("Thm 6.2: C_3 bookkeeping and non-positive exponents of R, rho", okC)

# Theorem 7.2, Steps 4-5, and (3.3).
ok = True
for _ in range(2000):
    p = rng.uniform(2, 10)
    q = p / (p - 1)
    a, b = p - 1, q - 1
    k0 = 1 / q + rng.uniform(0, 4)
    m = k0 + rng.uniform(1e-3, 4)
    ep = lambda k: (2 * k - 1) * p + 1
    eq = lambda k: (2 * k - 1) * q + 1
    for kj in (k0, m):
        th = q * kj
        ok &= math.isclose(a * th, p * kj, rel_tol=1e-12)
        ok &= math.isclose(a * (2 * th - 1), ep(kj), rel_tol=1e-12)
        ok &= math.isclose(2 * th - b, eq(kj), rel_tol=1e-12)
    ok &= math.isclose(ep(1 / q), p - 1, rel_tol=1e-12) and math.isclose(eq(1 / q), 3 - q, rel_tol=1e-12)
    ok &= ep(1 / q) > 0 and eq(1 / q) > 0 and math.isclose(a * b, 1, rel_tol=1e-12)
    k = rng.uniform(k0, k0 + 3)
    mm = 2 * k - k0
    ok &= math.isclose(ep(k), (ep(k0) + ep(mm)) / 2, rel_tol=1e-12)
    ok &= math.isclose(ep(k + 1) - ep(k), 2 * p, rel_tol=1e-12)
    tau = math.exp(rng.uniform(-10, 10))
    w0, w1 = math.exp(rng.uniform(0, 10)), None
    w1 = w0 * math.exp(rng.uniform(0, 10))
    ok &= min(1, tau**2) * w0 <= min(w0, tau**2 * w1) * (1 + 1e-12)
report("Thm 7.2 Steps 4-5 exponent identities; (3.3); min(1,tau^2) w_k0 <= min(w_k0, tau^2 w_m)", ok)

# Section 1.1 example: both limits in (1.1) equal a/2.
ok = True
for p in (1.5, 2.0, 3.0, 7.0):
    q = p / (p - 1)
    for aa in (0.3, 0.9, 1.0):
        j = 10.0**np.arange(4, 9)
        lam = (p / 2 * aa * j) ** (1 / p)
        lam1 = (p / 2 * aa * (j + 1)) ** (1 / p)
        mu = (q / 2 * aa * j) ** (1 / q)
        mu1 = (q / 2 * aa * (j + 1)) ** (1 / q)
        ok &= abs(lam[-1] ** (p - 1) * (lam1[-1] - lam[-1]) - aa / 2) < 1e-6
        ok &= abs(mu[-1] ** (q - 1) * (mu1[-1] - mu[-1]) - aa / 2) < 1e-6
report("Sec. 1.1 example: |lambda_j|^{p-1}(lambda_{j+1}-lambda_j) -> a/2, same for M", ok)

# Remark 8.1: a suitable dilation exists when A^{1/p} B^{1/q} < 1/2.
ok = True
for _ in range(20000):
    p = rng.uniform(1.05, 20)
    q = p / (p - 1)
    lA = rng.uniform(-5, 5)
    lB = q * (math.log(0.5 * rng.uniform(1e-3, 1 - 1e-3)) - lA / p)  # A^{1/p} B^{1/q} < 1/2
    llo, lhi = (math.log(2) + lB) / q, -(math.log(2) + lA) / p
    lt = (llo + lhi) / 2
    ok &= llo < lhi and lA + p * lt < math.log(0.5) and lB - q * lt < math.log(0.5)
report("Remark 8.1: (2A)^{1/p}(2B)^{1/q} < 1 gives t with A t^p < 1/2, B t^{-q} < 1/2", ok)

# Section 9: Fourier coefficients in the Cassese-Ramos example.
M = 4096
xg = 2 * np.pi * np.arange(M) / M
coef = lambda f, n: np.mean(f * np.exp(-1j * n * xg))
u = np.sin(xg)
cs = {n: coef(u, n) for n in range(-6, 7)}
ok = abs(cs[1] - 1 / (2j)) < 1e-12 and abs(cs[-1] + 1 / (2j)) < 1e-12
ok &= all(abs(cs[n]) < 1e-12 for n in cs if abs(n) != 1)
norm2 = sum((1 + n * n) ** 2 * abs(cs[n]) ** 2 for n in cs)
report("Prop. 9.2: coefficients of sin x are +-1/(2i) at n = +-1, ||Gu||^2_{l2(<n>^4)} = 2",
       ok and abs(norm2 - 2) < 1e-12, f"norm^2 = {norm2:.12f}")
ok = True
for N in range(1, 7):
    uN = np.sin(xg / 2) ** (2 * N)
    ok &= all(abs(coef(uN, n)) < 1e-12 for n in range(N + 1, N + 8))
    ok &= abs(coef(uN, N)) > 1e-6
report("Prop. 9.1: sin^{2N}(x/2) is a trigonometric polynomial of degree exactly N (N <= 6)", ok)
ok = math.cos(1) > 0.5
for _ in range(100000):
    tau = rng.uniform(1e-12, 1)
    A = math.exp(rng.uniform(-30, 30))
    xA = min(1.0, (4 * A) ** -2)
    lower = 0.25 * math.sqrt(xA) + tau * A
    ok &= lower >= 0.25 * math.sqrt(tau) * (1 - 1e-12)
    ok &= math.sqrt(xA) * A <= 0.25 + 1e-12
report("Prop. 9.2: (1/4) min(1, 1/(4A)) + tau A >= (1/4) tau^{1/2}; x_A^{1/2} A <= 1/4; cos 1 > 1/2", ok)

# Evidence only (not used in the paper): an explicit splitting shows K(tau, u; H^1_0, H^2_0) <= C tau^{1/2},
# so the exponent 1/2 in Proposition 9.2 cannot be improved.
from scipy.integrate import quad

S = lambda s: s**3 * (10 - 15 * s + 6 * s**2)     # C^2 step: S = S' = S'' = 0 at 0, S = 1, S' = S'' = 0 at 1
S1 = lambda s: 30 * s**2 * (1 - s) ** 2
S2 = lambda s: 60 * s * (1 - s) * (1 - 2 * s)

ratios = []
for tau in 10.0 ** -np.arange(2, 10):
    d = tau  # width of the layer; u1 = sin(x) S(x/d) S((2pi-x)/d), u0 = sin x - u1 (symmetric layers at 0, 2pi)
    def layer(fn):
        return d * quad(lambda s: fn(d * s, s), 0, 1, epsabs=0, epsrel=1e-11, limit=200)[0]
    u0sq = layer(lambda x, s: (math.sin(x) * (1 - S(s))) ** 2
                 + (math.cos(x) * (1 - S(s)) - math.sin(x) * S1(s) / d) ** 2)
    u1sq = layer(lambda x, s: (math.sin(x) * S(s)) ** 2
                 + (math.cos(x) * S(s) + math.sin(x) * S1(s) / d) ** 2
                 + (-math.sin(x) * S(s) + 2 * math.cos(x) * S1(s) / d + math.sin(x) * S2(s) / d**2) ** 2)
    middle = (2 * math.pi - 2 * d) + quad(lambda x: math.sin(x) ** 2, d, 2 * math.pi - d)[0]
    h1 = math.sqrt(2 * u0sq)
    h2 = math.sqrt(2 * u1sq + middle)
    ratios.append((h1 + tau * h2) / math.sqrt(tau))
report("Evidence: explicit splitting gives (|u0|_{H^1} + tau |u1|_{H^2}) / tau^{1/2} bounded",
       max(ratios) < 10 and min(ratios) >= 0.25,
       "ratios " + ", ".join(f"{v:.3f}" for v in ratios) + " for tau = 1e-2..1e-9")

print()
print(f"{sum(RESULTS)} of {len(RESULTS)} checks passed.")
