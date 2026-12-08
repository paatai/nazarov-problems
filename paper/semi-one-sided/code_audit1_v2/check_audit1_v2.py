"""Paper audit 1 (version 2): independent numerical checks of Section 9 of paper/semi-one-sided/main.tex.

Evidence only, not proof. Single-threaded (BLAS threads pinned to 1). Run: python3 check_audit1_v2.py
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import cmath
import math
import random

import mpmath as mp
import numpy as np

random.seed(20261208)
np.random.seed(20261208)
RESULTS = []


def check(name, ok, info=""):
    RESULTS.append(ok)
    print(("PASS  " if ok else "FAIL  ") + name + (("  " + info) if info else ""))


# ---------------------------------------------------------------- Lemma 9.1
def lemma91(N, ms, ell):
    """Atoms and coefficients of mu = mu_1 * ... * mu_n (positions in turns)."""
    n = len(ms)
    eps = [min(1.0 / (2 * m), ell / (2 * n)) for m in ms]
    atoms = {0.0: 1.0 + 0j}
    for m, e in zip(ms, eps):
        k = N - m
        c = -cmath.exp(-2j * math.pi * k * e)
        new = {}
        for t, a in atoms.items():
            new[t] = new.get(t, 0) + 0.5 * a
            new[t + e] = new.get(t + e, 0) + 0.5 * a * c
        atoms = new
    return atoms, eps


def muhat_product(N, ms, eps, k):
    val = 1.0 + 0j
    for m, e in zip(ms, eps):
        val *= 0.5 * (1 - cmath.exp(2j * math.pi * (k - (N - m)) * e))
    return val


def patterns(n, ell):
    X = n / ell
    yield "lacunary", [2 ** j for j in range(1, n + 1)]
    yield "dense", list(range(1, n + 1))
    yield "random-near", random.sample(range(1, int(5 * X) + n + 2), n)
    yield "random-far", random.sample(range(1, 10 ** 6), n)
    yield "mixed", sorted(set(list(range(1, n // 2 + 1)) + [3 ** j for j in range(1, n + 1)]))[:n]


worst_ratio = 0.0
n_cases = 0
ok_all = True
for n in range(1, 11):
    for ell in (1.0, 0.5, 0.25, 0.1, 0.03):
        for name, ms in patterns(n, ell):
            N = 10 ** 6 + 12345
            atoms, eps = lemma91(N, ms, ell)
            norm = sum(abs(a) for a in atoms.values())
            in_range = all(-1e-15 <= t <= ell / 2 + 1e-12 for t in atoms)
            few = len(atoms) <= 2 ** n
            hat = lambda k: muhat_product(N, ms, eps, k)
            ann = max(abs(hat(N - m)) for m in ms)
            hN = abs(hat(N))
            if n <= 8:  # cross-check the product formula against the atoms
                direct = sum(a * cmath.exp(2j * math.pi * N * t) for t, a in atoms.items())
                ok_all &= abs(abs(direct) - hN) < 1e-8
            ok_all &= in_range and few and norm <= 1 + 1e-12 and ann < 1e-9 and hN >= (ell / math.e) ** n * (1 - 1e-12)
            worst_ratio = max(worst_ratio, (ell / math.e) ** n / hN)
            n_cases += 1
check("Lemma 9.1 on %d (n, ell, pattern) cases: atoms in [0, ell/2], <= 2^n atoms, ||mu|| <= 1, "
      "mu^(k_j) = 0, |mu^(N)| >= (ell/e)^n" % n_cases, ok_all, "max (ell/e)^n/|mu^(N)| = %.3e" % worst_ratio)

# ------------------------------------------- Theorem E(i): T_mu and the Minkowski step on I'
def poly_eval(coef_by_pos, x):
    z = np.exp(2j * np.pi * x)
    out = np.zeros_like(z)
    for p, c in coef_by_pos.items():
        out += c * z ** p
    return out


ok = True
for trial in range(6):
    n = random.randint(1, 5)
    ell = random.choice([1.0, 0.5, 0.3])
    N = random.randint(40, 120)
    ks = sorted(random.sample(range(0, N), n))
    ms = [N - k for k in ks]
    coef = {k: complex(np.random.randn(), np.random.randn()) for k in ks}
    for j in range(25):
        coef[N + j] = complex(np.random.randn(), np.random.randn())
    atoms, eps = lemma91(N, ms, ell)
    x1 = random.random()
    xs_Ip = x1 + np.linspace(0, ell / 2, 4001)[:-1] + ell / 8000
    xs_I = x1 + np.linspace(0, ell, 8001)[:-1] + ell / 16000
    Th = np.zeros_like(xs_Ip, dtype=complex)
    for t, a in atoms.items():
        Th += a * poly_eval(coef, xs_Ip + t)
    lhs = math.sqrt(np.mean(np.abs(Th) ** 2) * (ell / 2))
    rhs = sum(abs(a) for a in atoms.values()) * math.sqrt(np.mean(np.abs(poly_eval(coef, xs_I)) ** 2) * ell)
    # multiplier identity: coefficient k of T_mu h equals mu^(k) h^(k)
    zs = np.exp(2j * np.pi * np.arange(512) / 512)
    vals = sum(a * np.array([sum(c * (z * cmath.exp(2j * math.pi * t)) ** p for p, c in coef.items()) for z in zs])
               for t, a in atoms.items())
    fft = np.fft.fft(vals) / 512
    mult_ok = all(abs(fft[k] - muhat_product(N, ms, eps, k) * coef.get(k, 0)) < 1e-9 for k in list(coef) + ks)
    head_ok = max(abs(fft[k]) for k in ks) < 1e-9
    ok &= lhs <= rhs * (1 + 1e-6) and mult_ok and head_ok
check("Theorem E(i): head of T_mu h vanishes, multiplier identity, ||T_mu h||_{L2(I')} <= ||mu|| ||h||_{L2(I)} (6 random h)", ok)

# ------------------------------------------------- Theorem E(ii): residue classes and the comb
ok = True
for trial in range(6):
    M = random.choice([2, 3, 5, 7])
    alpha = random.random()
    deg = 60
    c = np.random.randn(deg + 1) + 1j * np.random.randn(deg + 1)
    N = random.randint(10, deg)
    r = N % M
    csharp = c[r::M]
    h = lambda z: np.polyval(c[::-1], z)
    hs = lambda w: np.polyval(csharp[::-1], w)
    z = np.exp(2j * np.pi * np.random.rand(50))
    roots = np.exp(2j * np.pi * np.arange(M) / M)
    rhs = sum(zeta ** (-r) * h(zeta * z) for zeta in roots) / M
    ok &= np.max(np.abs(z ** r * hs(z ** M) - rhs)) < 1e-8
    ok &= abs(csharp[(N - r) // M] - c[N]) == 0
    s = (np.arange(200000) + 0.5) / 200000
    inA_M = np.cos(2 * np.pi * (M * s - alpha)) > 0
    inA_1 = np.cos(2 * np.pi * (s - alpha)) > 0
    zz = np.exp(2j * np.pi * s)
    ok &= np.array_equal(inA_M, np.cos(2 * np.pi * ((M * s) % 1 - alpha)) > 0)
    ok &= abs(inA_M.mean() - 0.5) < 1e-4
    lhs = np.mean(np.abs(hs(zz)) ** 2 * inA_1)
    rhs2 = np.mean(np.abs(h(zz)) ** 2 * inA_M)
    ok &= lhs <= rhs2 * (1 + 1e-9)
check("Theorem E(ii): z^r h#(z^M) = M^-1 sum zeta^-r h(zeta z); h#^(N') = h^(N); comb = preimage of A_{1,alpha}; "
      "int_{A_1}|h#|^2 <= int_{A_M}|h|^2 (6 random h)", ok)

# ---------------------------- Theorem E(i): truncated extremal problem vs the bound (evidence only)
def dual_bound(positions, target_index, ell, rho):
    p = np.array(positions, dtype=float)
    d = p[:, None] - p[None, :]
    with np.errstate(divide="ignore", invalid="ignore"):
        G = np.where(d == 0, ell, (np.exp(2j * np.pi * d * ell) - 1) / (2j * np.pi * d))
    G = (G + G.conj().T) / 2
    w, V = np.linalg.eigh(G)
    w = np.maximum(w, 0.0)  # rounding-level negative eigenvalues; rho^2 >= 1e-8 keeps the error negligible
    e = np.zeros(len(p))
    e[target_index] = 1
    ce = np.abs(V.conj().T @ e) ** 2
    f = lambda t: float(np.sum(ce / ((1 - t) + t * w / rho ** 2)))
    lo, hi = 1e-12, 1 - 1e-12
    for _ in range(200):  # golden section on the convex function t -> e* Q_t^{-1} e
        a = lo + (hi - lo) * 0.381966
        b = lo + (hi - lo) * 0.618034
        if f(a) < f(b):
            hi = b
        else:
            lo = a
    return math.sqrt(f((lo + hi) / 2))


worst = 0.0
ok = True
rows = []
for ell in (0.5, 0.25):
    for rho in (1e-2, 1e-3, 1e-4):
        for name, ks_rel in (("n=0", []), ("dense n=2", [1, 2]), ("lacunary n=3", [2, 4, 8]), ("dense n=3", [1, 2, 3])):
            N = 64
            T = 400
            positions = [N - m for m in ks_rel] + list(range(N, N + T))
            V = dual_bound(positions, len(ks_rel), ell, rho)
            n = len(ks_rel)
            bound = math.sqrt(2) * (math.e / ell) ** n * rho ** (ell / 2)
            worst = max(worst, V / bound)
            ok &= V <= bound
            rows.append("ell=%.2f rho=%.0e %-13s V_trunc<=%.3e  bound=%.3e" % (ell, rho, name, V, bound))
check("Theorem E(i), truncated extremal value (head + 400 block coefficients, Lagrange dual upper bound) <= "
      "sqrt2 (e/ell)^n rho^(ell/2) in 24 cases", ok, "max ratio %.3e" % worst)
for line in rows:
    print("      " + line)

# ---------------------------------------- Theorem F: pigeonhole for the arc in F (random configurations)
ok = True
min_ratio = float("inf")
for trial in range(3000):
    q = random.randint(1, 6)
    a = random.uniform(1, 50)
    lengths = np.random.dirichlet(np.ones(q)) * a * random.uniform(0.2, 1.0)
    starts = np.random.uniform(-1000, 1000, q)
    omega = random.uniform(1 / (4 * a), 1 / (2 * a))
    arcs = []
    for s0, L in zip(starts, lengths):
        u = (omega * s0) % 1.0
        arcs.append((u, u + omega * L))
    pts = []
    for u, v in arcs:
        if v <= 1:
            pts.append((u, v))
        else:
            pts.append((u, 1.0))
            pts.append((0.0, v - 1))
    pts.sort()
    merged = []
    for u, v in pts:
        if merged and u <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], v))
        else:
            merged.append((u, v))
    gaps = [merged[i + 1][0] - merged[i][1] for i in range(len(merged) - 1)]
    gaps.append(1 - merged[-1][1] + merged[0][0])
    longest = max(gaps)
    min_ratio = min(min_ratio, longest * 2 * q)
    ok &= longest >= 1 / (2 * q) - 1e-12
check("Theorem F: complement of the image of omega E (E = q intervals, |E| <= a) contains an arc >= 1/(2q) "
      "(3000 random cases)", ok, "min longest*2q = %.4f" % min_ratio)

# ------------------------------------------------------------------------------- constants
c1 = 128 * math.log(2 * math.e)
check("Theorem F, q = 1: 128 log(2e) = %.4f (paper: approx 216.7)" % c1, abs(c1 - 216.72) < 0.01)
ok = all(128 * q * math.log(2 * math.e * q) < 6144 * q ** 2 * (math.log(100) + 576 * q ** 4 * math.log(8))
         for q in range(1, 1001)) and c1 < 1024 * math.log(51200)
check("Theorem F implies constructor Theorem 2 (128q log(2eq) below 1024 log 51200 and 6144 q^2 log(100*8^(576 q^4)), q <= 1000)", ok)
ok = True
for i in range(1, 2001):
    ell = i / 2000
    m = math.ceil(6 / ell ** 2 - 1e-12)
    ok &= (math.e / ell <= 100 * 8.0 ** min(m * m, 300)) and (ell / 2 >= 1 / (8 * m))
check("Theorem E(i) implies constructor Corollary 4.3 (e/ell <= 100*8^(m^2), ell/2 >= 1/(8m), m = ceil(6/ell^2)), 2000 values of ell", ok)
check("Theorem E(ii) implies constructor Theorem 1: 2e < 51200 and 1/4 >= 1/32", 2 * math.e < 51200)
c93 = 192 * math.log(2) + 384 * math.log(384)
check("Remark 9.3: 96*2*log2 + 384 log(192/(1/2)) = %.2f" % c93, abs(c93 - (96 * 2 * math.log(2) + 384 * math.log(192 / 0.5))) < 1e-9)
kappa = 2 * math.log2(72)
check("Remark 9.4: kappa = 2 log2 72 = %.4f, 24 pi (1 + kappa) = %.2f" % (kappa, 24 * math.pi * (1 + kappa)), abs(24 * math.pi * (1 + kappa) - 1005.8) < 0.1)
ok = True
for _ in range(20000):
    kap = random.uniform(0, 20)
    lY0 = random.uniform(0, 30)
    ldelta = -random.uniform(0, 200)
    lX = random.uniform(-150, 30)
    if lX <= kap * (lY0 - lX) + math.log(2) + ldelta / 2:
        ok &= lX <= math.log(2) + lY0 + ldelta / (2 + 2 * kap) + 1e-9
check("Remark 9.4: X <= (Y0/X)^kappa 2 delta^(1/2), Y0 >= 1, implies X <= 2 Y0 delta^(1/(2+2kappa)) (random tests)", ok)
check("Proposition 9.5: R = 32b/pi^2 gives (1/pi)(2b/R)^(1/2) = 1/4; threshold 8*64/pi^2 = %.4f" % (512 / math.pi ** 2),
      abs((1 / math.pi) * math.sqrt(2 * math.pi ** 2 / 32) - 0.25) < 1e-15 and abs(512 / math.pi ** 2 - 51.876) < 1e-3)

# --------------------------------------------------------------- Proposition 9.5: the kernel K
mp.mp.dps = 30
K = lambda s: (2 / mp.pi ** 2) if s == 0 else mp.log(abs((1 + s) / (1 - s))) / (mp.pi ** 2 * s)
ok = True
for s in (mp.mpf("0.3"), mp.mpf("0.9"), mp.mpf("1.7"), mp.mpf("-2.5"), mp.mpf("6")):
    avg = mp.quad(lambda t: abs(mp.sin(t)) / (mp.pi * abs(s - mp.exp(1j * t)) ** 2), [0, mp.pi / 2, mp.pi, 3 * mp.pi / 2, 2 * mp.pi]) / (2 * mp.pi)
    ok &= abs(avg - K(s)) < mp.mpf(10) ** -20
check("Proposition 9.5: K(sigma) equals the circle average of the half-plane Poisson kernel (5 values)", ok)
intK = 2 * mp.quad(K, [0, 1, 2, mp.inf])
normK2 = 2 * mp.quad(lambda s: K(s) ** 2, [0, 1, 2, mp.inf])
check("Proposition 9.5: int K = %s, ||K||_2^2 = %s, 2/pi^2 = %s" % (mp.nstr(intK, 15), mp.nstr(normK2, 15), mp.nstr(2 / mp.pi ** 2, 15)),
      abs(intK - 1) < 1e-15 and abs(normK2 - 2 / mp.pi ** 2) < 1e-15)
i1 = mp.quad(lambda x: x ** 2 / mp.sinh(x) ** 2, [0, mp.inf])
i2 = mp.quad(lambda x: x ** 2 / mp.cosh(x) ** 2, [0, mp.inf])
check("Proposition 9.5: int x^2/sinh^2 = pi^2/6, int x^2/cosh^2 = pi^2/12", abs(i1 - mp.pi ** 2 / 6) < 1e-20 and abs(i2 - mp.pi ** 2 / 12) < 1e-20)
a1 = mp.quad(lambda t: abs(mp.sin(t)), [0, mp.pi, 2 * mp.pi]) / (2 * mp.pi)
a2 = mp.quad(lambda t: mp.log(abs(mp.sin(t))), [0, mp.pi / 2, mp.pi, 3 * mp.pi / 2, 2 * mp.pi]) / (2 * mp.pi)
check("Proposition 9.5: circle averages of |sin t| and log|sin t| are 2/pi and -log 2", abs(a1 - 2 / mp.pi) < 1e-20 and abs(a2 + mp.log(2)) < 1e-20)
ok = True
for s in (0.1, 0.5, 0.99, 1.01, 3.0):
    ok &= abs(float(K(mp.mpf(s))) - float(K(mp.mpf(-s)))) < 1e-15 and float(K(mp.mpf(s))) > 0
check("Proposition 9.5: K is even and positive (sample points)", ok)

# ---------------------------------------------------------------- Section 9.4: the half-circle weight
ok = True
for _ in range(10000):
    t = random.uniform(-math.pi, math.pi)
    ok &= abs(((1 + cmath.exp(1j * t)) ** 2).real - 2 * math.cos(t) * (1 + math.cos(t))) < 1e-12
rs = np.linspace(0, 0.5, 501)
th = np.linspace(0, 2 * np.pi, 2001)
Wv = (1 + rs[:, None] * np.exp(1j * th[None, :])) ** 2
mn = Wv.real.min()
ok &= abs(mn - 0.25) < 1e-12 and mn >= 0.25 - 1e-12
ts = np.linspace(-np.pi, np.pi, 100001)
g = 2 * np.cos(ts) * (1 + np.cos(ts))
ok &= g.max() <= 4 + 1e-12 and np.all(g[np.cos(ts) <= 0] <= 1e-12)
check("Section 9.4: Re(1+e^{it})^2 = 2cos t(1+cos t) <= 4 on T and <= 0 where cos t <= 0; min Re(1+w)^2 on |w|<=1/2 is 1/4", ok)

# -------------------------------------------------- Proposition 9.6: the test functions v_r
ok = True
zeta0 = cmath.exp(2j * math.pi * 0.3)
x = (np.arange(200000) + 0.5) / 200000
z = np.exp(2j * np.pi * x)
for rr in (0.5, 0.9, 0.99):
    N = 7
    v = z ** N * math.sqrt(1 - rr ** 2) / (1 - rr * np.conj(zeta0) * z)
    P = (1 - rr ** 2) / np.abs(z - rr * zeta0) ** 2
    ok &= np.max(np.abs(np.abs(v) ** 2 - P)) < 1e-9 and abs(np.mean(np.abs(v) ** 2) - 1) < 1e-6
check("Proposition 9.6: |v_r|^2 = P_{r zeta0} on T and ||v_r||_2 = 1", ok)

print()
print("%d of %d checks passed." % (sum(RESULTS), len(RESULTS)))
