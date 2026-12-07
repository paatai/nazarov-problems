"""Independent numerical checks for paper audit 1 (evidence only, not proofs).

Single-threaded; runs in about 15 s:  python3 audit_checks.py > audit_checks.txt
"""
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"

import math
import numpy as np

rng = np.random.default_rng(20261207)


def log_R(y, n):
    """log R_n(y) for a switching sequence n = (0 = n_0 < ... < n_m = q)."""
    q = len(y) - 1
    num = 0.0
    for l in range(len(n) - 1):
        for j in range(n[l], n[l + 1]):
            num += math.log(abs(y[n[l + 1]] - y[j]))
    den = sum(math.log(abs(y[0] - y[j])) for j in range(1, q + 1))
    return num - den


def log_I(y, tau):
    """log I_tau(y) by dynamic programming over switching sequences."""
    q = len(y) - 1
    F = [math.inf] * (q + 1)
    F[0] = 0.0
    for b in range(1, q + 1):
        s = 0.0
        best = math.inf
        for a in range(b - 1, -1, -1):
            s += math.log(abs(y[b] - y[a]))
            best = min(best, F[a] + s - math.log(tau))
        F[b] = best
    return F[q] - sum(math.log(abs(y[0] - y[j])) for j in range(1, q + 1))


def random_switching(q):
    inner = sorted(rng.choice(np.arange(1, q), size=rng.integers(0, q), replace=False)) if q > 1 else []
    return [0] + [int(t) for t in inner] + [q]


def exponents(n, q):
    e = [0] * (q + 1)
    m = len(n) - 1
    for l in range(1, m):
        e[n[l]] = n[l] - n[l - 1]
    e[q] = q - n[m - 1] - 1
    return e


print("1. Lemma 3.1/3.2: Mobius bookkeeping")
worst, min_e, sum_ok = 0.0, 0, True
for _ in range(2000):
    q = int(rng.integers(1, 12))
    y = rng.normal(size=q + 1) + 1j * rng.normal(size=q + 1)
    p = complex(rng.normal(), rng.normal()) * 2
    A, B = complex(rng.normal(), rng.normal()), complex(rng.normal(), rng.normal())
    phi = lambda z: A / (z - p) + B
    n = random_switching(q)
    e = exponents(n, q)
    min_e = min(min_e, min(e[1:]))
    sum_ok &= sum(e[1:]) == q - 1
    lhs = log_R(y, n)
    rhs = log_R(phi(y), n) + sum(e[i] * math.log(abs(y[i] - p) / abs(y[0] - p)) for i in range(1, q + 1))
    worst = max(worst, abs(lhs - rhs))
print(f"   max |log R(y) - log R(phi y) - sum e_i log(|y_i-p|/|y_0-p|)| = {worst:.2e}; min e_i = {min_e}; sum e_i = q-1: {sum_ok}")


def separated_on_circle(q, Delta, r=1.0, near_antipode=False):
    """y_0,...,y_{q-1} mutually Delta-separated on the circle |z| = r, y_q arbitrary."""
    th_D = 2 * math.asin(min(1.0, Delta / (2 * r)))
    for _ in range(10000):
        if near_antipode:
            start = math.pi - (q - 2) * th_D / 2 + rng.uniform(-th_D, th_D)
            ang = [0.0] + [start + k * th_D * (1 + 1e-9) for k in range(q - 1)]
        else:
            ang = [0.0] + list(rng.uniform(0, 2 * math.pi, size=q - 1))
        pts = r * np.exp(1j * np.array(ang))
        d = np.abs(pts[:, None] - pts[None, :]) + np.eye(q) * 10 * r
        if d.min() >= Delta * (1 - 1e-12):
            yq = r * np.exp(1j * rng.uniform(0, 2 * math.pi))
            if np.abs(pts - yq).min() > 1e-9:
                return np.append(pts, yq)
    return None


def voronoi_pole(y, Delta, r=1.0):
    """The pole of Lemma 5.1, following its proof (grid search over the arc P)."""
    q = len(y) - 1
    a0 = np.angle(y[0])
    beta = np.mod(np.angle(y[1:]) - a0, 2 * math.pi)
    s = 1.0 if int(np.argmin(beta)) + 1 != q else -1.0
    th_D = 2 * math.asin(min(1.0, Delta / (2 * r)))
    best = None
    for t in np.linspace(0, th_D / 2, 4001):
        p = -r * np.exp(1j * (a0 + s * t))
        dmin = np.abs(y[1:] - p).min()
        if best is None or dmin > best[0]:
            best = (dmin, p)
    dmin, p = best
    v1 = np.abs(y[1:] - p).max() <= abs(y[0] - p) * (1 + 1e-12)
    return p, dmin, v1


print("2. Lemma 5.1 (V1), (V2) and Proposition 5.2 (a)-(c), circle of radius 1")
kap = lambda tau: 9 / 8 + (2 / 0.24565978189645553) * math.log(1 / tau)
worst_v2, all_v1, n_cfg = math.inf, True, 0
slack = {"a": -math.inf, "b": -math.inf, "c": -math.inf}
for trial in range(600):
    q = int(rng.integers(2, 14))
    Delta = float(rng.uniform(0.05, 1.5)) if trial % 2 else float(rng.uniform(0.02, 0.3))
    y = separated_on_circle(q, Delta, near_antipode=(trial % 3 == 0))
    if y is None:
        continue
    n_cfg += 1
    Dl = min(np.abs(y[i] - y[j]) for i in range(q) for j in range(i + 1, q))
    D = np.abs(y[1:] - y[0]).max()
    p, dmin, v1 = voronoi_pole(y, Dl)
    all_v1 &= bool(v1)
    worst_v2 = min(worst_v2, dmin / Dl)
    for tau in (1.0, 0.5):
        k = kap(tau)
        li = log_I(list(y), tau)
        slack["a"] = max(slack["a"], li - (math.log(2 / tau**2) + k * math.log(16 * D / Dl**2)))
        if D < 2:
            slack["b"] = max(slack["b"], li - (math.log(2 / tau**2) + k * math.log(2 * D / (Dl * math.sqrt(4 - D**2)))))
        slack["c"] = max(slack["c"], li - (math.log(2 / tau**2) + k * math.log(math.sqrt(65) * D**2 / Dl**2)))
print(f"   {n_cfg} configurations: (V1) always: {all_v1}; min over configurations of min_i |y_i - p| / Delta = {worst_v2:.4f} (>= 1/8 = 0.125)")
print("   max of log I_tau - log(bound), tau in {1, 1/2}: " + ", ".join(f"({k}) {v:.2f}" for k, v in slack.items()) + "  (all < 0)")
print("   Prop 5.2(a) chain: with D = 3r (allowed by the hypotheses) 16rD/Delta^2 = 48 r^2/Delta^2 > 32 r^2/Delta^2")

print("3. Proposition 5.2(c): crossing of 16/s and 2/sqrt(4-s^2)")
s = np.linspace(1e-6, 2 - 1e-9, 2_000_001)
mm = np.minimum(16 / s, 2 / np.sqrt(4 - s**2))
print(f"   max_s min(16/s, 2/sqrt(4-s^2)) = {mm.max():.6f}, sqrt(65) = {math.sqrt(65):.6f}, at s^2 = {s[mm.argmax()]**2:.6f} (256/65 = {256/65:.6f})")
x = np.linspace(0, math.pi, 1_000_001)
print(f"   min over [0, pi] of sin(x/8) - sin(x)/8 = {np.min(np.sin(x/8) - np.sin(x)/8):.3e} (>= 0)")


def g_interval(w, s0):
    u = (2 * w - (1 + s0)) / (1 - s0)
    rt = np.sqrt(u * u - 1 + 0j)
    return np.log(np.maximum(np.abs(u + rt), np.abs(u - rt)))


print("4. Lemma 2.6, Steps 3-4: max of g_E(T(z)) over dist(z, A) <= 2 delta, divided by sqrt(6 delta)/sin(Theta/4)")
worst = 0.0
for Theta in (0.3, 1.0, 2.0, math.pi, 4.5, 6.0):
    th0 = Theta / 2
    xs = np.exp(1j * np.linspace(-th0, th0, 801))
    us = np.exp(1j * np.linspace(0, 2 * math.pi, 241))
    for delta in (1e-4, 1e-3, 1e-2, 0.05, 0.25):
        z = (xs[:, None] + 2 * delta * us[None, :]).ravel()
        val = g_interval((z + 1 / z) / 2, math.cos(th0)).max()
        worst = max(worst, val / (math.sqrt(6 * delta) / math.sin(Theta / 4)))
print(f"   worst ratio = {worst:.4f} (<= 1)")

print("5. Corollary 7.6 for tau < 1 (golden configuration, q = 3)")
al = (math.sqrt(5) - 1) / 2
y = [0j] + [complex(np.exp(2j * math.pi * (j - 1) * al)) for j in range(1, 4)]
P2 = abs(2 * math.sin(math.pi * al)) * abs(2 * math.sin(2 * math.pi * al))
taus = np.linspace(0.5, 1.0, 50001)
viol = [t for t in taus if log_I(y, t) > math.log(2 / t**2) + 1e-12]
print(f"   I_1 = {math.exp(log_I(y, 1.0)):.6f} = P_2 = {P2:.6f}; I_tau = P_2/tau; I_tau > 2/tau^2 exactly for tau > {min(viol):.5f} (2/P_2 = {2/P2:.5f})")

print("6. Section 7.2 arithmetic")
fib = [1, 2]
while len(fib) < 40:
    fib.append(fib[-1] + fib[-2])


def z_count(N):
    c = 0
    for f in reversed(fib):
        if f <= N:
            N -= f
            c += 1
    return c


ok_sub = all(z_count(a + b) <= z_count(a) + z_count(b) for a in range(0, 400) for b in range(0, 400))
ok_fm = all(z_count(fib[m - 1] - 1) == m // 2 for m in range(1, 35))
phi = (1 + math.sqrt(5)) / 2
ok_phi = all(fib[m - 1] <= phi**m for m in range(1, 35))
print(f"   z(a+b) <= z(a)+z(b) for a, b < 400: {ok_sub}; z(F_m - 1) = floor(m/2) for m <= 34: {ok_fm}; F_m <= phi^m: {ok_phi}")
print(f"   log(1.13)/(2 log phi) = {math.log(1.13)/(2*math.log(phi)):.4f}")
g_star = 0.6304
print(f"   1 + 2 gamma* = {1 + 2*g_star:.4f}, 1 + 4 gamma* = {1 + 4*g_star:.4f} (gamma* = 0.6304)")
