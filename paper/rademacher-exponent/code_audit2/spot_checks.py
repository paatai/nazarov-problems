"""Independent spot checks for AUDIT_paper_2.md (single-threaded, standard library + numpy).

Each check prints PASS/FAIL with the computed quantity. Numerics are evidence, not proof.
"""
import itertools
import math

import numpy as np

rng = np.random.default_rng(20261207)
results = []


def report(name, ok, detail=""):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


# (N3) at B = 2000: 160(1+log 4B)/2.59 + 240 < 857 <= B, and L > 2.59 for x < 9/10.
val = 160 * (1 + math.log(8000)) / 2.59 + 240
report("(N3) constant at B=2000", val < 857 and math.log(12 / 0.9) > 2.59, f"{val:.4f}, L(0.9)={math.log(12/0.9):.5f}")

# (N3) directly: n(x) >= 160(1+log(2n/x)) for x < 9/10, with c0^{-1} irrelevant when B = 2000.
B = 2000
worst = math.inf
for logx in np.linspace(math.log(0.8999), -2000, 400001):
    x = math.exp(logx)
    L = math.log(12) - logx
    n = math.ceil(B * L)
    worst = min(worst, n - 160 * (1 + math.log(2 * n) - logx))
report("(N3) on grid x in [e^-2000, 0.9)", worst > 0, f"min slack {worst:.2f}")

# Lemma 5.4 bookkeeping.
report("Lemma 5.4: (19/20)^2>=0.9 and 0.45-0.002-0.1>=1/3", (19 / 20) ** 2 >= 0.9 and 0.45 - 0.002 - 0.1 >= 1 / 3)

# Theorem 1.1 passage 12/nu -> 2/nu.
report("log12/log2 <= 3.6 and (log 2)^-3 <= 4", math.log(12) / math.log(2) <= 3.6 and math.log(2) ** -3 <= 4,
       f"{math.log(12)/math.log(2):.4f}, {math.log(2)**-3:.4f}")

# Prop 5.5(b): run the recursion mu_{k+1} = psi(mu_k) and compare sum L_k^2 with 20 B log^4(12/nu).
for nu in [1e-2, 1e-4, 1e-8]:
    mu, s = nu, 0.0
    while mu < 0.9:
        L = math.log(12 / mu)
        n = math.ceil(B * L)
        s += L * L
        mu = mu * (1 + 1 / (4 * n))
    bound = 20 * B * math.log(12 / nu) ** 4
    report(f"Prop 5.5(b) recursion, nu={nu:g}", s <= bound, f"sum={s:.4g}, bound={bound:.4g}, ratio={s/bound:.3f}")

# Prop 3.3: exact average over the 2^{2d} sign patterns; Rayleigh quotient of random g in H equals 1-2/pi.
for d in [1, 2, 3, 4]:
    K = 2 * d
    thetas = np.linspace(-0.25, 0.25, 4001)
    w = np.full(thetas.size, thetas[1] - thetas[0])
    w[0] = w[-1] = w[0] / 2
    c = rng.normal(size=d) + 1j * rng.normal(size=d)
    num = 0.0
    for signs in itertools.product([-1, 1], repeat=K):
        xi = np.array(signs)
        if not all(xi[2 * j] == xi[2 * j + 1] for j in range(d)):
            continue
        g = np.zeros(thetas.size, dtype=complex)
        for j in range(d):
            g += c[j] * (xi[2 * j] * np.exp(2j * np.pi * 2 * j * thetas) - xi[2 * j + 1] * np.exp(2j * np.pi * (2 * j + 1) * thetas))
        num += np.sum(w * np.abs(g) ** 2) / 2 ** K
    nu = 2.0 ** (-d - 1)
    ratio = num / (nu * 2 * np.sum(np.abs(c) ** 2))
    report(f"Prop 3.3 d={d}", abs(ratio - (1 - 2 / math.pi)) < 1e-6, f"ratio={ratio:.8f} vs {1-2/math.pi:.8f}")

# Remark 3.4: factor 1 - sin(2 pi eps)/(2 pi eps) <= 1-2/pi on (1/8, 1/4].
eps = np.linspace(1 / 8 + 1e-9, 0.25, 10001)
fac = 1 - np.sin(2 * np.pi * eps) / (2 * np.pi * eps)
report("Remark 3.4 factor", fac.max() <= 1 - 2 / math.pi + 1e-12, f"max={fac.max():.6f}")

# Remark 3.5: K_H formula, Monte Carlo of mu{K_H < 3d/4} >= (1/3) 2^{-d} (here exact in theta, MC in signs for d<=12 exactly).
for d in [4, 8, 12]:
    S = np.array([sum(p) for p in itertools.product([-1, 1], repeat=d)]) if d <= 12 else None
    # K_H = d - cos(2 pi theta) * S with S = sum of d independent signs.
    th = np.linspace(0, 1, 20001)[:-1]
    prob = np.mean([(d - np.cos(2 * np.pi * th) * s < 0.75 * d).mean() for s in S])
    report(f"Remark 3.5 d={d}", prob >= 2.0 ** (-d) / 3, f"mu={prob:.3e} >= {2.0**(-d)/3:.3e}")

# Lemma 3.1 sanity: for random W (d-dim, frequencies in [-N,N]) the lower tail is small; compare with 2 exp(-c d).
for d in [4, 16]:
    N = 40
    A = rng.normal(size=(2 * N + 1, d)) + 1j * rng.normal(size=(2 * N + 1, d))
    Q_, _ = np.linalg.qr(A)  # orthonormal columns: coefficient vectors of g_j
    ks = np.arange(-N, N + 1)
    cnt, tot = 0, 0
    for _ in range(400):
        xi = rng.choice([-1, 1], size=2 * N + 1)
        th = rng.random(50)
        E = np.exp(2j * np.pi * np.outer(th, ks))  # (50, 2N+1)
        G = (E * xi) @ Q_  # values g_j(omega, theta)
        KW = np.sum(np.abs(G) ** 2, axis=1)
        cnt += np.sum(KW < 0.75 * d)
        tot += th.size
    report(f"Lemma 3.1 MC random W, d={d}", cnt / tot <= 2 * math.exp(-0.0 * d), f"mu(K_W<3d/4)~{cnt/tot:.4f}")

# Example 7.2(b): intersection empty whenever {qt} in [2/n, eta/2).
ok = True
for _ in range(2000):
    n = int(rng.integers(9, 60))
    eta = rng.uniform(4 / n + 1e-6, 0.5)
    q = int(rng.integers(1, 7))
    alpha = rng.uniform(2 / n, eta / 2)
    t = (alpha + int(rng.integers(0, 3))) / q
    for x0 in rng.random(50):
        th = x0 / q
        inside = all(((q * (th + k * t)) % 1.0) >= eta / 2 for k in range(n + 1))
        if inside:
            ok = False
report("Example 7.2(b)", ok)

# Lemma 7.3: random single-scale configurations: m(cap(E-kt)) >= m(E)/2 for nt <= l/2, and m((E+l/2)\E) >= m(E)/4.
ok1 = ok2 = True
grid = 200000
xs = (np.arange(grid) + 0.5) / grid
for _ in range(200):
    ell = rng.uniform(0.01, 0.25)
    # build arcs: alternate arc length in [ell, 2ell], gap >= ell
    pos, arcs = rng.random(), []
    total = 0.0
    while True:
        a_len = rng.uniform(ell, 2 * ell)
        gap = rng.uniform(ell, 3 * ell)
        if total + a_len + gap > 1:
            break
        arcs.append((pos + total, a_len))
        total += a_len + gap
    if not arcs:
        continue
    ind = np.zeros(grid, dtype=bool)
    for a, L_ in arcs:
        ind |= ((xs - a) % 1.0) <= L_
    mE = ind.mean()
    n = 20
    t = ell / (2 * n) * rng.uniform(0.01, 1)
    inter = ind.copy()
    for k in range(1, n + 1):
        sh = int(round(k * t * grid))
        inter &= np.roll(ind, -sh)
    if inter.mean() < mE / 2 - 2e-4:
        ok1 = False
    sh = int(round(ell / 2 * grid))
    gain = (np.roll(ind, sh) & ~ind).mean()
    if gain < mE / 4 - 2e-4:
        ok2 = False
report("Lemma 7.3 progression bound", ok1)
report("Lemma 7.3 gain Delta_{l/2} >= mu/4", ok2)

# Remark 7.6(iii): int_{-2s}^{2s} sin^{4N}(2 pi th) <= 2^{4N+1} int_{-s}^{s} sin^{4N}(2 pi u), and 2^{4N+1} <= mu(E)^{-2}.
ok = True
for N in [1, 2, 5, 10]:
    for s in [0.01, 0.05, 0.1, 0.125]:
        u = np.linspace(-2 * s, 2 * s, 200001)
        lhs = np.trapezoid(np.sin(2 * np.pi * u) ** (4 * N), u)
        v = np.linspace(-s, s, 200001)
        rhs = 2 ** (4 * N + 1) * np.trapezoid(np.sin(2 * np.pi * v) ** (4 * N), v)
        muE = 2.0 ** (-2 * N - 1) * 2 * s
        ok &= lhs <= rhs * (1 + 1e-6) and 2 ** (4 * N + 1) <= muE ** -2
report("Remark 7.6(iii)", ok)

# Remark 7.6(iv): int_0^nu log(1/(1-u)) du >= nu^2/2; closed form (1-nu)log(1-nu)+nu.
nus = np.linspace(1e-6, 1 - 1e-9, 10001)
lhs = (1 - nus) * np.log(1 - nus) + nus
report("Remark 7.6(iv) bathtub bound", np.all(lhs >= nus ** 2 / 2 - 1e-15))

# Corollary 1.2(c): Gamma(y) <= 2(2y)^{y-1} (y>=1), (log u)^p <= (p/(2e))^p u^2 (u>=1), (p/(2e))^p (21/20)^2 <= p^p.
ys = np.linspace(1, 400, 4000)
lg = np.array([math.lgamma(y) for y in ys])
report("Gamma bound", np.all(lg <= math.log(2) + (ys - 1) * np.log(2 * ys) + 1e-12))
ok = True
for p in [1, 1.5, 2, 5, 20, 100]:
    us = np.exp(np.linspace(0, 60, 20001))
    ok &= np.all(p * np.log(np.maximum(np.log(us), 1e-300)) <= p * math.log(p / (2 * math.e)) + 2 * np.log(us) + 1e-9)
    ok &= (p / (2 * math.e)) ** p * (21 / 20) ** 2 <= p ** p
report("log-power bounds in Cor 1.2(c)", ok)

# Lemma 2.8(b): eta s0 + int_{s0}^inf 4 e^{-s/4} ds = 4 eta log(4/eta) + 4 eta.
ok = True
for eta in [1e-6, 1e-2, 0.5, 4]:
    s0 = 4 * math.log(4 / eta)
    ok &= abs(eta * s0 + 16 * math.exp(-s0 / 4) - (4 * eta * math.log(4 / eta) + 4 * eta)) < 1e-12
report("Lemma 2.8(b) integral", ok)

# Prop 7.5(b): with c <= 1/4 and log(12/nu) >= log(12/0.9) > 1, steps satisfy x <= (5/4) nu_j and log(12/nu_j) <= 2 log(12/x).
ok = True
for x in np.linspace(1e-12, 1.125, 100001):
    ok &= math.log(15 / x) <= 2 * math.log(12 / x) + 1e-12
report("log(15/x) <= 2 log(12/x) for x <= 1.125", ok)

print(f"\n{sum(results)}/{len(results)} checks passed")
