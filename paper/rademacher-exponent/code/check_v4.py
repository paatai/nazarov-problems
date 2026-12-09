"""Checks for version 4, Section 11 ("Beyond product sets") and Proposition 13.7.

Part 1 checks the numerical constants used in the proofs.
Part 2 checks the identity for r_j in Proposition 11.16 in exact arithmetic.
Part 3 checks Proposition 11.21 for q = 2, 3 by exhaustive search.
Part 4 tests Lemmas 11.2, 11.4, 11.7 and 11.10 on random examples.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 check_v4.py > check_v4.txt
"""
import itertools
import math
from fractions import Fraction

import numpy as np

rng = np.random.default_rng(20261209)
failures = []


def check(name, ok, detail=""):
    print(("ok    " if ok else "FAIL  ") + name + (": " + detail if detail else ""))
    if not ok:
        failures.append(name)


log = math.log
pi = math.pi

# ---------------------------------------------------------------- Part 1
print("Part 1. Constants")

# Lemma 11.14: n <= 4 L_N + 1, L_N = (2 pi / sqrt 3) N sqrt(N^2 - 1); 10 n < 147.7 N^2.
worst = 0.0
for N in range(2, 200001):
    LN = 2 * pi / math.sqrt(3) * N * math.sqrt(N * N - 1)
    worst = max(worst, 10 * (4 * LN + 1) / N ** 2)
check("Lemma 11.14: 10(4L_N+1) < 147.7 N^2 for 2 <= N <= 2e5", worst < 147.7, "max ratio %.4f" % worst)
check("Lemma 11.14: 10*8*pi/sqrt3 + 10/4 < 147.7", 80 * pi / math.sqrt(3) + 2.5 < 147.7,
      "%.4f" % (80 * pi / math.sqrt(3) + 2.5))
check("Lemma 11.14: log(147.7/6) < 3.21", log(147.7 / 6) < 3.21, "%.5f" % log(147.7 / 6))
check("Lemma 11.14: 3/4 - 1/8 = 5/8 and p/2 > (5/8)(p - 2n e) <=> e^{c0 d} < 10n/p",
      Fraction(3, 4) - Fraction(1, 8) == Fraction(5, 8) and (Fraction(5, 8) - Fraction(1, 2)) * 8 == 1)
# sum_{k in W} (k - kbar)^2 = N(N^2-1)/12
ok = all(abs(sum((j - (N - 1) / 2) ** 2 for j in range(N)) - N * (N * N - 1) / 12) < 1e-9 for N in range(1, 60))
check("Lemma 11.14: sum (k-kbar)^2 = N(N^2-1)/12", ok)

# Theorem 11.15
kap = Fraction(1, 20)
val = (1 - kap) ** 2 - (1 + kap ** 2) / 2
check("Theorem 11.15: (1-k)^2 - (1+k^2)/2 = 0.40125", val == Fraction(40125, 100000), str(val))
check("Theorem 11.15: 0.40125/2 >= 1/5", Fraction(40125, 200000) >= Fraction(1, 5))
check("Theorem 11.15: 1/log 4 <= 0.73", 1 / log(4) <= 0.73, "%.4f" % (1 / log(4)))
check("Theorem 11.15: log(5/6) < 0", log(5 / 6) < 0)
check("Theorem 11.15: 3.21 <= 1.292 log 12", 3.21 <= 1.292 * log(12), "%.4f" % (1.292 * log(12)))
check("Theorem 11.15: 3 <= 1.21 log 12", 3 <= 1.21 * log(12), "%.4f" % (1.21 * log(12)))
check("Theorem 11.15: 2(2+1.292) <= 6.59", 2 * (2 + 1.292) <= 6.59, "%.3f" % (2 * (2 + 1.292)))
check("Theorem 11.15: 0.73+1.21 = 1.94, 6.59 <= 8, 1.94 <= 3", abs(0.73 + 1.21 - 1.94) < 1e-12)
# direct check of the final inequality on a grid of (p, N, g, c0, d) values
worst = -1e9
for c0 in (1.0, 0.5, 0.1, 0.01):
    for p in (1.0, 0.5, 1e-2, 1e-6, 1e-20):
        for N in (1, 2, 3, 10, 1000, 10 ** 9):
            for gA in (0.5, 0.1, 1e-3, 1e-30):          # g/A <= 1/2
                for A in (2.0, 10.0, 1e3):
                    g = gA * A
                    if g > 1:
                        continue
                    lp, lN, lg = log(6 / p), log(N + 1), log(2 * A / g)
                    dmax = math.ceil((lp + 2 * log(N) + 3.21) / c0) - 1 if N > 1 else 0
                    dmax = max(dmax, 0)
                    lhs = log(5 * (N + 1) / p) + (2 * dmax + 3) * log(A / g)
                    rhs = (8 / c0 + 3) * (lp + lN) * lg
                    worst = max(worst, lhs - rhs)
check("Theorem 11.15: log(5(N+1)/p) + (2d+3)log(A/g) <= C14 (l_p+l_N) l_g on a grid", worst <= 0,
      "max excess %.3g" % worst)

# Theorem 11.13
v = (math.sqrt(1 - 1 / 160) - math.sqrt(1 / 20)) ** 2
check("Theorem 11.13: (sqrt(1-1/160)-sqrt(1/20))^2 >= 0.597", v >= 0.597, "%.5f" % v)
check("Theorem 11.13: 0.597 >= 1/20 >= nu/(10A)", 0.597 >= 1 / 20)
check("Theorem 11.13: beta <= 1/8 and beta/20 <= 1/160", (1 / 2) ** 3 / 20 <= 1 / 160)

# Proposition 11.16
check("Prop 11.16(b): pi^2/49 < 3/8", pi ** 2 / 49 < 3 / 8, "%.4f" % (pi ** 2 / 49))
check("Prop 11.16(b): 3d/8 <= 3(d-1)/4 for d >= 2", all(3 * d / 8 <= 3 * (d - 1) / 4 for d in range(2, 1000)))
s = sum(Fraction(1, 4 ** (j + 5)) for j in range(1, 200))
check("Prop 11.16(d): sum_{j>=1} M_{j+1}^{-2} = 1/3072 (to 1e-100)", abs(float(s - Fraction(1, 3072))) < 1e-100)
check("Prop 11.16(d): 4 pi^2/3072 < 1/2", 4 * pi ** 2 / 3072 < 0.5, "%.5f" % (4 * pi ** 2 / 3072))
check("Prop 11.16(d): sum 2pi/M_{j+1} = 2pi/32 < 1", 2 * pi / 32 < 1, "%.4f" % (2 * pi / 32))
check("Prop 11.16(a): 2 sin(pi r) <= 2 pi r", all(2 * math.sin(pi * r) <= 2 * pi * r + 1e-15
                                                  for r in np.linspace(0, 0.5, 1001)))
# (a): M-1 > pi sqrt(2d) gives d pi^2/(M-1)^2 < 1/2; asymptotics of (d-1)/(log N/log log N)
rows = []
for d in (10, 100, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
    M = 2 * math.floor((pi * math.sqrt(2 * d) + 1) / 2) + 2
    while M - 1 <= pi * math.sqrt(2 * d):
        M += 2
    assert d * pi ** 2 / (M - 1) ** 2 < 0.5 and M <= pi * math.sqrt(2 * d) + 3
    logN = log(M ** d - M + 1) if d < 50 else d * log(M)   # log(M^d - M + 1) = d log M + o(1)
    rows.append("d=%d M=%d ratio=%.3f" % (d, M, (d - 1) / (logN / log(logN))))
print("      Prop 11.16(a): (d-1)/(log N/loglog N): " + "; ".join(rows))

# Lemma 11.1(b): log(2/nu) + 2 c^-k log^k(4/nu) <= ((log2)^(1-k) + 2^(k+1) c^-k) log^k(2/nu)
worst = -1e9
for k in (1.0, 1.5, 2.0, 3.0, 6.0):
    for c in (0.01, 0.3, 1.0, 5.0):
        for nu in np.logspace(-300, 0, 400):
            l2 = log(2 / nu)
            lhs = l2 + 2 * c ** (-k) * log(4 / nu) ** k
            rhs = (log(2) ** (1 - k) + 2 ** (k + 1) * c ** (-k)) * l2 ** k
            worst = max(worst, (lhs - rhs) / rhs)
check("Lemma 11.1(b): constant of the converse", worst <= 1e-12, "max rel. excess %.2g" % worst)

# Proposition 11.8(a): K = ceil(2/h) <= 3/h, an arc of length h >= 2/K contains a cell
ok = all(math.ceil(2 / h) <= 3 / h for h in np.linspace(1e-4, 1, 20001))
check("Prop 11.8(a): ceil(2/h) <= 3/h for h in (0,1]", ok)

# Remark 11.9(ii) and Corollary 11.22: logarithmic inequalities for L = log(2/mu) >= log 2
worst = -1e9
for mu in np.logspace(-200, 0, 2001):
    L = log(2 / mu)
    worst = max(worst, log(8 / mu) - 3 * L, log(12 / mu) - 3.6 * L, log(16 / mu) - 4 * L,
                log(24 / mu) - 4.6 * L)
check("Cor 11.22: log(8/mu)<=3L, log(12/mu)<=3.6L, log(16/mu)<=4L, log(24/mu)<=4.6L", worst <= 1e-12,
      "max excess %.2g" % worst)
worst = -1e9
for A in (2.0, 3.0, 10.0, 1e6):
    for mu in np.logspace(-100, 0, 201):
        for ell in np.logspace(-100, -1e-9, 51):
            lhs = log(8 * A / (ell * mu))
            rhs = math.log2(8 * A) * log(2 / (ell * mu))
            worst = max(worst, lhs - rhs)
check("Remark 11.9(ii): log(8A/(l nu)) <= log2(8A) log(2/(l nu))", worst <= 1e-9, "max excess %.2g" % worst)
ok = True
for A in np.linspace(2, 1e4, 5000):
    Cp = 5 * math.log2(16 * A)
    ok &= max(3.6 * math.log2(4 * A), 4.6 * math.log2(8 * A), 4 * math.log2(16 * A), 3 * math.log2(8 * A)) <= Cp
    c11 = 6.0   # C11 = 2/c0 + 4 >= 6
    c = 1 / (2 * c11 * Cp)
    ok &= 2 * c * math.log2(2 * A) <= 0.5
check("Cor 11.22: all factors C'' <= C' = 5 C11 log2(16A), and 2c log2(2A) <= 1/2", ok)

# ---------------------------------------------------------------- Part 2
print("Part 2. Proposition 11.16: exact identity for r_j")
ok = True
count = 0
for M in (4, 6, 8, 16):
    for d in range(2, 7):
        for eps in itertools.product((1, -1), repeat=d):
            beta = [Fraction(1 - e, 4) for e in eps]
            phi = sum(beta[i] * Fraction(1, M ** (i + 1)) for i in range(d))
            for j in range(1, d + 1):
                r = sum(beta[i - 1] * Fraction(1, M ** (i - j)) for i in range(j + 1, d + 1))
                x = M ** j * phi - beta[j - 1] - r          # must be an integer
                ok &= x.denominator == 1
                ok &= 0 <= r <= Fraction(1, 2 * (M - 1))
                # e(beta_j) = xi_{k_j}
                ok &= (beta[j - 1] == 0) == (eps[j - 1] == 1)
                count += 1
check("Prop 11.16: k_j phi = integer + beta_j + r_j, 0 <= r_j <= 1/(2(M-1))", ok, "%d cases" % count)
ok = True
count = 0
for d in range(1, 9):
    Ms = [2 ** (j + 4) for j in range(1, d + 2)]
    ks = [math.prod(Ms[:j]) for j in range(1, d + 1)]
    for eps in itertools.product((1, -1), repeat=d):
        beta = [Fraction(1 - e, 4) for e in eps]
        phi = sum(beta[i] / math.prod(Ms[:i + 1]) for i in range(d))
        for j in range(1, d + 1):
            r = sum(beta[i - 1] / math.prod(Ms[j:i]) for i in range(j + 1, d + 1))
            x = ks[j - 1] * phi - beta[j - 1] - r
            ok &= x.denominator == 1 and 0 <= r <= Fraction(1, Ms[j])
            count += 1
check("Prop 11.16(d): k'_j phi' = integer + beta'_j + r'_j, 0 <= r'_j <= 1/M_{j+1} (truncated twist)", ok,
      "%d cases" % count)
# eigenvalues for M = 8, d = 2 (condition M-1 > pi sqrt(2d) holds) and M = 16, d = 4
for M, d in ((8, 2), (16, 4), (32, 6)):
    G = np.zeros((d, d), dtype=complex)
    pats = list(itertools.product((1, -1), repeat=d))
    for eps in pats:
        beta = [(1 - e) / 4 for e in eps]
        phi = sum(beta[i] * M ** -(i + 1) for i in range(d))
        eta = np.array([eps[j] * np.exp(2j * pi * (M ** (j + 1)) * phi) for j in range(d)])
        G += np.outer(eta.conj(), eta) / len(pats)
    ev = np.linalg.eigvalsh(G)
    check("Prop 11.16(a),(c): M=%d d=%d: %d eigenvalues < 1/2, max %.3f >= (d-1)^2/d" % (M, d, int((ev < 0.5).sum()),
          ev.max()), (ev < 0.5).sum() >= d - 1 and (M - 1 < d * pi or ev.max() >= (d - 1) ** 2 / d - 1e-12))

# ---------------------------------------------------------------- Part 3
print("Part 3. Proposition 11.21 for q = 2, 3")


def projective_plane(q):
    vecs = [v for v in itertools.product(range(q), repeat=3) if any(v)]
    reps = []
    seen = set()
    for v in vecs:
        if v in seen:
            continue
        orbit = {tuple((a * x) % q for x in v) for a in range(1, q)}
        seen |= orbit
        reps.append(min(orbit))
    n = len(reps)
    Nm = np.zeros((n, n), dtype=int)
    for i, P in enumerate(reps):
        for j, l in enumerate(reps):
            Nm[i, j] = int(sum(a * b for a, b in zip(P, l)) % q == 0)
    return n, Nm


def vc_dimension(family, ground):
    best = 0
    for size in range(1, len(ground) + 1):
        found = False
        for F0 in itertools.combinations(ground, size):
            traces = {frozenset(x for x in F0 if x in F) for F in family}
            if len(traces) == 2 ** size:
                found = True
                break
        if not found:
            break
        best = size
    return best


for q in (2, 3):
    n, Nm = projective_plane(q)
    check("q=%d: n = q^2+q+1" % q, n == q * q + q + 1)
    check("q=%d: N N^T = N^T N = qI + J" % q, (Nm @ Nm.T == q * np.eye(n, dtype=int) + 1).all()
          and (Nm.T @ Nm == q * np.eye(n, dtype=int) + 1).all())
    pts, lns = range(n), range(n)
    theta_family = [frozenset(i for i in pts if not Nm[i, j]) for j in lns]      # E^theta for theta in I_j
    omega_family = [frozenset(j for j in lns if not Nm[i, j]) for i in pts]      # E_omega for omega in Z cap Omega_i
    v1 = vc_dimension(theta_family, list(pts))
    v2 = vc_dimension(omega_family, list(lns))
    v3 = vc_dimension(omega_family + [frozenset()], list(lns))
    check("q=%d: VC dims: theta-sections %d, nonempty omega-sections %d, with empty section %d" % (q, v1, v2, v3),
          (v1, v2, v3) == (2, 2, 3))
    best = 0
    for mask in range(1, 2 ** n):
        X = [i for i in pts if mask >> i & 1]
        Y = [j for j in lns if not Nm[X, j].any()]
        best = max(best, len(X) * len(Y))
    bound = q * n * n / (q + 1) ** 2
    check("q=%d: max |X'||Y''| over incidence-free pairs = %d <= qn^2/(q+1)^2 = %.3f" % (q, best, bound),
          best <= bound + 1e-12)
    check("q=%d: q/(q+1)^2 <= (q^2/n)/q" % q, q / (q + 1) ** 2 <= (q * q / n) / q)

# ---------------------------------------------------------------- Part 4
print("Part 4. Random tests of Lemmas 11.2, 11.4, 11.7, 11.10")

# Lemma 11.2
ok = True
for _ in range(20000):
    K = int(rng.integers(1, 30))
    x = rng.random(K) ** rng.choice([1, 3, 10])
    y = rng.random(K)
    y = y / y.sum() * rng.random()
    nu = float((x * y).sum())
    if nu <= 0:
        continue
    ok &= bool(((x >= nu / 2) & (x * y >= nu / (2 * K))).any())
check("Lemma 11.2 on 20000 random instances", ok)

# Lemma 11.4: discrete model, Omega = m equally likely points, G = union of cells of [0,1)
ok = True
for trial in range(3000):
    m = int(rng.integers(1, 40))
    cells = int(rng.integers(1, 40))
    Gmask = rng.random(cells) < rng.uniform(0.2, 1)
    if not Gmask.any():
        continue
    F = rng.integers(-5, 6, size=m).astype(float)
    H = rng.integers(-5, 6, size=cells).astype(float)
    if rng.random() < 0.2:
        F[rng.random(m) < 0.3] = -np.inf
        H[rng.random(cells) < 0.3] = np.inf
    strict = bool(rng.random() < 0.5)
    E = (F[:, None] < H[None, :]) if strict else (F[:, None] <= H[None, :])
    E = E & Gmask[None, :]
    nuG = E.sum() / (m * cells)
    if nuG == 0:
        continue
    rho = nuG / (Gmask.sum() / cells)
    cand = sorted(set(F.tolist()) | {np.inf, -np.inf})
    cstar = min(c for c in cand if (F <= c).mean() >= rho / 2)
    X = F <= cstar
    Gp = Gmask & ((H > cstar) if strict else (H >= cstar))
    ok &= X.mean() >= rho / 2 - 1e-12
    ok &= Gp.sum() / cells >= nuG / 2 - 1e-12
    ok &= bool(E[np.ix_(X, Gp)].all())
check("Lemma 11.4 on 3000 random discrete threshold sets", ok)


# Lemma 11.7: atoms with at most s random arcs; P(X_t) for t on a fine grid
def covers(arcs, a, ell):
    """Is [a, a+ell) mod 1 contained in the union of the arcs (start, length)?"""
    pts = np.linspace(a, a + ell, 64) % 1.0
    inside = np.zeros_like(pts, dtype=bool)
    for st, ln in arcs:
        inside |= ((pts - st) % 1.0) <= ln
    return bool(inside.all())


ok = True
worst = np.inf
for trial in range(150):
    atoms = int(rng.integers(5, 25))
    s = int(rng.integers(1, 6))
    secs = []
    for _ in range(atoms):
        k = int(rng.integers(0, s + 1))
        starts = np.sort(rng.random(k))
        arcs = []
        for i, st in enumerate(starts):
            gap = (starts[(i + 1) % k] - st) % 1.0 if k > 1 else 1.0
            arcs.append((st, gap * rng.uniform(0, 0.95)))
        secs.append(arcs)
    nu = np.mean([sum(ln for _, ln in a) for a in secs])
    if nu == 0:
        continue
    ell = nu / (4 * s)
    grid = np.linspace(0, 1, 801, endpoint=False)
    best = max(np.mean([covers(a, t, ell * 0.999) for a in secs]) for t in grid)
    worst = min(worst, best / (0.75 * nu))
    ok &= best >= 0.75 * nu - 1e-9
check("Lemma 11.7 on 150 random sets (max_t P(X_t) >= 3nu/4)", ok, "min ratio to 3nu/4: %.3f" % worst)

# Lemma 11.10: arcs of {|P|^2 < t} for P with N consecutive frequencies (|P|^2 has degree <= N-1)
ok = True
maxexcess = -10
theta = np.linspace(0, 1, 2 ** 15, endpoint=False)
for trial in range(400):
    N = int(rng.integers(1, 13))
    c = rng.normal(size=N) + 1j * rng.normal(size=N)
    vals = np.abs(np.exp(2j * pi * np.outer(theta, np.arange(N))) @ c) ** 2
    for q_ in (0.05, 0.2, 0.5, 0.8, 0.95):
        t = np.quantile(vals, q_)
        mask = vals < t
        if mask.all() or not mask.any():
            arcs = 1 if mask.any() else 0
        else:
            arcs = int((mask & ~np.roll(mask, 1)).sum())
        maxexcess = max(maxexcess, arcs - max(N - 1, 1))
        ok &= arcs <= max(N - 1, 1)
check("Lemma 11.10 on 400 random P, 5 thresholds each (#arcs <= max(N-1,1))", ok,
      "max of #arcs - max(N-1,1): %d" % maxexcess)

print()
print("FAILURES: %d" % len(failures) + ("" if not failures else " " + ", ".join(failures)))
