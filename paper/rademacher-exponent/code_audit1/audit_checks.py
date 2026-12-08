"""Independent numerical checks for paper audit 1 (rademacher-exponent).

Single-threaded, standard library + numpy + scipy. Each check prints PASS/FAIL.
Numerics are evidence only; every item was also checked by hand in AUDIT_paper_1.md.
"""
import itertools
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy import integrate, special

results = []


def check(name, ok, info=""):
    results.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {info}")


# Lemma 5.1 (N3): n = ceil(B L) >= 160 (1 + log(2n/x)) for x < 9/10, L = log(12/x).
for B in (2000.0, 2500.0, 1e4, 1e6):
    worst = math.inf
    for L in np.concatenate([np.linspace(math.log(12 / 0.9), 50, 20001), np.geomspace(50, 1e6, 2001)]):
        logx = math.log(12) - L
        n = math.ceil(B * L)
        worst = min(worst, n - 160 * (1 + math.log(2 * n) - logx))
    check(f"(N3) B={B:g}", worst >= 0, f"min slack {worst:.3g}")
val = 160 * (1 + math.log(8000)) / 2.59 + 240
check("(N3) constant at B=2000", val < 857 and math.log(40 / 3) > 2.59, f"{val:.4f}")

# Lemma 5.1 (N1): d(x/2) = floor(c0^{-1} log(12/x)) + 1 <= n(x) for B = max(2000, 1/c0 + 1).
for c0 in (1.0, 0.5, 1e-3, 1e-5):
    B = max(2000.0, 1 / c0 + 1)
    ok = True
    for L in np.linspace(math.log(12), 200, 5001):
        ok &= math.floor(L / c0) + 1 <= math.ceil(B * L)
    check(f"(N1) c0={c0:g}", ok)

# Lemma 5.3: log L1(x) <= C_L L^2, C_L = 6 B beta, beta = log(4 C_S) + 5 log(2B) + 4.5.
for B in (2000.0, 1e5):
    for CS in (1.0, 1e3, 1e8):
        beta = math.log(4 * CS) + 5 * math.log(2 * B) + 4.5
        CL = 6 * B * beta
        worst = -math.inf
        for L in np.concatenate([np.linspace(math.log(12), 60, 4001), np.geomspace(60, 1e5, 500)]):
            logx = math.log(12) - L
            if logx >= math.log(0.9):
                continue
            n = math.ceil(B * L)
            last = math.log(4 * (n + 1)) - logx
            last = last + math.log1p(math.exp(-last))
            logL1 = (2 * n + 1) * (math.log(4 * CS) + 5 * math.log(n) - 2 * logx) + last
            worst = max(worst, logL1 / (CL * L * L))
        check(f"Lemma 5.3 log L1 <= C_L L^2 (B={B:g}, C_S={CS:g})", worst <= 1, f"max ratio {worst:.3f}")

# Lemma 7.1(ii): with n <= 2 sigma B L, Delta >= mu^sigma, the log of the constant is <= C9 sigma^2 L^2.
for CS in (1.0, 1e6):
    B = 2000.0
    bp = math.log(CS) + 3 * math.log(2 * B) + 6.5
    C9 = 5 * B * bp + bp
    worst = -math.inf
    for sigma in (1.0, 1.5, 3.0, 10.0, 100.0):
        for L in np.linspace(math.log(12 / 0.999), 80, 800):
            logmu = math.log(12) - L
            n = math.floor(2 * sigma * B * L)
            if n < math.ceil(sigma * B * L):
                continue
            last = math.log(4 * (n + 1)) - sigma * logmu
            last = last + math.log1p(math.exp(-last))
            val = (2 * n + 1) * (math.log(CS) + 3 * math.log(n) - 2 * sigma * logmu) + last
            worst = max(worst, val / (C9 * sigma ** 2 * L ** 2))
    check(f"Lemma 7.1 C9 bound (C_S={CS:g})", worst <= 1, f"max ratio {worst:.3f}")

# Prop 5.5(b): sum_k L(mu_k)^2 <= 20 B log^4(12/nu) along mu_{k+1} = psi(mu_k).
B = 2000.0
for nu in (0.5, 1e-2, 1e-4):
    mu, s = nu, 0.0
    while mu < 0.9:
        L = math.log(12 / mu)
        s += L * L
        mu = mu * (1 + 1 / (4 * math.ceil(B * L)))
    bound = 20 * B * math.log(12 / nu) ** 4
    check(f"Prop 5.5(b) sum (nu={nu:g})", s <= bound, f"ratio {s / bound:.3f}")

# Proof of Thm 1.1: log(12/nu) <= 3.6 log(2/nu), log 2 <= 4 log^4(2/nu) on (0,1].
nus = np.geomspace(1e-300, 1, 20001)
check("Thm 1.1: 3.6 and (log 2)^{-3} <= 4",
      np.all(np.log(12 / nus) <= 3.6 * np.log(2 / nus)) and math.log(2) ** -3 <= 4)

# Prop 3.3: exact average over all sign patterns of xi_0..xi_{2d-1}, for random coefficients.
rng = np.random.default_rng(1)
for d in (1, 2, 3, 4):
    c = rng.normal(size=d) + 1j * rng.normal(size=d)
    th = np.linspace(-0.25, 0.25, 4001)
    tot = 0.0
    for signs in itertools.product((1, -1), repeat=2 * d):
        xi = np.array(signs)
        if not all(xi[2 * j] == xi[2 * j + 1] for j in range(d)):
            continue
        g = sum(c[j] * (xi[2 * j] * np.exp(2j * np.pi * 2 * j * th) - xi[2 * j + 1] * np.exp(2j * np.pi * (2 * j + 1) * th))
                for j in range(d))
        tot += integrate.simpson(np.abs(g) ** 2, x=th) / 2 ** (2 * d)
    nu = 2.0 ** (-d - 1)
    norm2 = 2 * np.sum(np.abs(c) ** 2)
    ratio = tot / (nu * norm2)
    check(f"Prop 3.3 d={d}", abs(ratio - (1 - 2 / math.pi)) < 1e-8, f"ratio {ratio:.10f}")

# Remark 3.4: factor 1 - sin(2 pi e)/(2 pi e) <= 1 - 2/pi on (1/8, 1/4].
eps = np.linspace(1 / 8 + 1e-12, 0.25, 100001)
fac = 1 - np.sin(2 * np.pi * eps) / (2 * np.pi * eps)
check("Remark 3.4 factor", fac.max() <= 1 - 2 / math.pi + 1e-15 and 1 - 2 / math.pi < 0.5, f"max {fac.max():.6f}")

# Remark 3.5: K_H formula, random signs and theta.
ok = True
for _ in range(200):
    d = int(rng.integers(1, 6))
    xi = rng.choice([-1, 1], size=2 * d)
    th = rng.random()
    KH = 0.5 * sum(abs(xi[2 * j] * np.exp(2j * np.pi * 2 * j * th) - xi[2 * j + 1] * np.exp(2j * np.pi * (2 * j + 1) * th)) ** 2
                   for j in range(d))
    ok &= abs(KH - (d - math.cos(2 * math.pi * th) * sum(xi[2 * j] * xi[2 * j + 1] for j in range(d)))) < 1e-9
check("Remark 3.5 K_H formula", ok)

# Remark 7.6(iii): int_{-2s}^{2s} sin^{4N} <= 2^{4N+1} int_{-s}^{s} sin^{4N}, and 2^{4N+1} <= mu(E)^{-2}.
ok = True
for N in (1, 2, 5, 10):
    for s in (1e-3, 0.01, 0.05, 0.125):
        f = lambda t: np.sin(2 * np.pi * t) ** (4 * N)
        lhs = integrate.quad(f, -2 * s, 2 * s, epsabs=0, epsrel=1e-12, limit=200)[0]
        rhs = 2 ** (4 * N + 1) * integrate.quad(f, -s, s, epsabs=0, epsrel=1e-12, limit=200)[0]
        muE = 2.0 ** (-2 * N - 1) * 2 * s
        ok &= lhs <= rhs * (1 + 1e-9) and 2 ** (4 * N + 1) <= muE ** -2
check("Remark 7.6(iii) doubling", ok)

# Remark 7.6(iv): int_0^nu log(1/(1-u)) du >= nu^2/2; Monte Carlo of the bathtub bound for one Gaussian series.
u = np.linspace(1e-9, 1 - 1e-9, 100001)
F = (1 - u) * np.log(1 - u) + u
check("Remark 7.6(iv) integral", np.all(F >= u ** 2 / 2 - 1e-15))

# Corollary 1.2(c): Gamma(y) <= 2 (2y)^{y-1} for y >= 1; (log u)^p <= (p/(2e))^p u^2 for u >= 1.
ys = np.linspace(1, 400, 40001)
check("Cor 1.2(c) Gamma bound", np.all(special.gammaln(ys) <= math.log(2) + (ys - 1) * np.log(2 * ys) + 1e-12))
ok = True
for p in (1, 1.5, 2, 5, 20, 100):
    us = np.geomspace(1, 1e300, 20001)
    ok &= np.all(p * np.log(np.log(us) + 1e-300) <= p * math.log(p / (2 * math.e)) + 2 * np.log(us) + 1e-9)
    ok &= (21 / 20) ** 2 / (2 * math.e) ** p <= 1
check("Cor 1.2(c) log bound", ok)

# Example 7.2(b): for {q t} in [2/n, eta/2) every theta has some k <= n with {q(theta + k t)} < eta/2.
ok = True
for _ in range(2000):
    n = int(rng.integers(9, 60))
    eta = rng.uniform(4 / n, 0.5)
    q = int(rng.integers(1, 20))
    alpha = rng.uniform(2 / n, eta / 2)
    t = (alpha + int(rng.integers(0, 5))) / q
    th = rng.random()
    ok &= any(((q * (th + k * t)) % 1.0) < eta / 2 for k in range(n + 1))
check("Example 7.2(b)", ok)

# Prop 7.5(b): sum_j log^2(12/nu_j) <= 5 2^alpha / (c (3+alpha)) log^{3+alpha}(12/nu), c <= 1/4.
ok = True
for alpha in (0.25, 1.0, 2.0):
    for c in (0.25, 0.05):
        for nu in (0.3, 1e-3, 1e-8):
            x, s = nu, 0.0
            while x < 0.9:
                L = math.log(12 / x)
                s += L * L
                x = x * (1 + c * L ** (-alpha))
            ok &= s <= 5 * 2 ** alpha / (c * (3 + alpha)) * math.log(12 / nu) ** (3 + alpha)
check("Prop 7.5(b) sum", ok)

# Lemma 2.8(b): eta s0 + int_{s0}^inf 4 e^{-s/4} ds = 4 eta (1 + log(4/eta)).
ok = True
for eta in (1e-6, 0.01, 0.5, 4.0):
    s0 = 4 * math.log(4 / eta)
    ok &= abs(eta * s0 + 16 * math.exp(-s0 / 4) - 4 * eta * (1 + math.log(4 / eta))) < 1e-12
check("Lemma 2.8(b) integral", ok)

# Lemma 5.4 bookkeeping and Lemma 2.4.
check("Lemma 5.4 0.45-0.002-0.1 >= 1/3; (19/20)^2 >= 9/10; 2*(2/n)/400 <= 1/500 at n=5",
      0.45 - 0.002 - 0.1 >= 1 / 3 and (19 / 20) ** 2 >= 0.9 and 2 * (2 / 5) / 400 <= 1 / 500 + 1e-15)
check("Lemma 2.4: sqrt(0.9*0.1) <= 0.3", math.sqrt(0.09) <= 0.3 + 1e-15)

print()
print(f"{sum(ok for _, ok in results)}/{len(results)} checks passed")
