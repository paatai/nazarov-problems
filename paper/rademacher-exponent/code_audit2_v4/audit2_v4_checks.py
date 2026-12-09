"""Paper auditor 2, version 4 of paper/rademacher-exponent: independent checks of Section 11 and Section 12.

Part A. Constants of Theorem 1.7, Theorem 11.5, Proposition 11.8, Remarks 11.9(ii), 11.12(i), 11.17 (exact arithmetic).
Part B. Lemma 11.7: the bound 3nu/4 is attained (uniformly rotated arc), and random multi-arc tests with exact arc geometry.
Part C. Lemmas 11.10/11.11 + Lemma 11.7 pipeline (proof of Theorem 1.7(b)) on random band-limited f with random constants b
        in a finite sign model: arcs per section <= max(N-1,1); product subset X x I of the sublevel set E* with
        P(X) >= 3nu/4, m(I) = nu/(4D).
Part D. Section 12: one-free-zero values, untwisted atom ratios (exact Toeplitz eigenvalues), digit-alignment eigenvalues
        (exact enumeration of all 2^d sign patterns), count of atom rows in code_D outputs.
Part E. Proposition 11.21 for q = 2, 3, 4 (GF(4) built by hand): N N^T = qI + J, VC dimensions, maximal |X||Y| of
        incidence-free pairs versus Haemers' bound q(q - sqrt q + 1)^2 (attained for q = 4) and the paper's qn^2/(q+1)^2.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 audit2_v4_checks.py > audit2_v4_checks.txt
"""
import itertools
import math
import re
from fractions import Fraction as Fr

import numpy as np

rng = np.random.default_rng(4042)
fails = []


def check(name, ok, detail=""):
    print(("ok    " if ok else "FAIL  ") + name + (": " + detail if detail else ""))
    if not ok:
        fails.append(name)


pi = math.pi
log = math.log

# ------------------------------------------------------------------ Part A
print("Part A. Constants (exact arithmetic in nu, A, N, K, s, q, h)")
nu, A, N, K, s, q, h = (Fr(1, 7), Fr(5, 2), 13, 9, 6, Fr(2, 9), Fr(3, 11))
D = max(N - 1, 1)
# eq (11.1): factor exp(C11 log(6/p) log(2A/g)); Lemma 11.7: p = 3nu/4, g = nu/(4D)
check("Thm 1.7: 6/(3nu/4) = 8/nu", 6 / (Fr(3, 4) * nu) == 8 / nu)
check("Thm 1.7: 2A/(nu/(4D)) = 8AD/nu <= 8AN/nu (D = max(N-1,1) <= N)",
      2 * A / (nu / (4 * D)) == 8 * A * D / nu and all(max(n - 1, 1) <= n for n in range(1, 10 ** 4)))
check("Rem 11.12(i): spectrum in [-N,N]: 2N+1 consecutive, D = 2N, 2A/(nu/(8N)) = 16AN/nu",
      2 * A / (nu / (4 * (2 * N))) == 16 * A * N / nu)
check("Thm 11.5(a): sides nu/2, nu/(2K): 12/nu and 4AK/nu",
      6 / (nu / 2) == 12 / nu and 2 * A / (nu / (2 * K)) == 4 * A * K / nu)
check("Thm 11.5(b): sides nu/(2K), nu/2: 12K/nu and 4A/nu",
      6 / (nu / (2 * K)) == 12 * K / nu and 2 * A / (nu / 2) == 4 * A / nu)
check("Thm 11.5(d): sides nu/4, nu/(4K): 24/nu and 8AK/nu",
      6 / (nu / 4) == 24 / nu and 2 * A / (nu / (4 * K)) == 8 * A * K / nu)
check("Prop 11.8(a): sides qh/3, h/3: 18/(qh) and 6A/h", 6 / (q * h / 3) == 18 / (q * h) and 2 * A / (h / 3) == 6 * A / h)
check("Prop 11.8(b): sides 3nu/4, nu/(4s): 8/nu and 8As/nu",
      6 / (Fr(3, 4) * nu) == 8 / nu and 2 * A / (nu / (4 * s)) == 8 * A * s / nu)
ok = all(math.ceil(2 / hh) <= 3 / hh + 1e-12 and 1 / math.ceil(2 / hh) >= hh / 3 - 1e-12
         for hh in np.linspace(1e-4, 1, 20001))
check("Prop 11.8(a), Rem 11.17: K = ceil(2/h) <= 3/h and 1/K >= h/3 on (0,1]", ok)
# Remark 11.9(ii): log(8/nu) <= 3 log(2/nu) and log(8A s/nu) <= log2(8A) log(2/(l nu)) with s <= 1/l
worst = -1e9
for AA in [2, 2.5, 4, 10, 100, 1e4]:
    for nn in np.geomspace(1e-12, 1, 300):
        for ll in np.geomspace(1e-12, 0.999, 300):
            s_ = math.floor(1 / ll)
            lhs = log(8 / nn) * log(8 * AA * s_ / nn)
            rhs = 3 * math.log2(8 * AA) * log(2 / nn) * log(2 / (nn * ll))
            worst = max(worst, lhs - rhs)
check("Rem 11.9(ii): log(8/nu) log(8As/nu) <= 3 log2(8A) log(2/nu) log(2/(nu l)), s = floor(1/l)", worst <= 1e-9,
      "max excess %.2e" % worst)
# Cor 11.22: case constants vs C' = 5 C11 log2(16A)
okc = True
for AA in [2, 3, 10, 1e3, 1e6]:
    Cp = 5 * math.log2(16 * AA)
    for cpp in [3.6 * math.log2(4 * AA), 4.6 * math.log2(8 * AA), 4 * math.log2(16 * AA), 3 * math.log2(8 * AA)]:
        okc &= cpp <= Cp
    okc &= 2 * math.log2(2 * AA) / (10 * 6 * math.log2(16 * AA)) <= 0.5  # C11 >= 6
check("Cor 11.22: C'' in {3.6log2(4A), 4.6log2(8A), 4log2(16A), 3log2(8A)} <= 5log2(16A); 2c log2(2A) <= 1/2", okc)

# ------------------------------------------------------------------ Part B
print("Part B. Lemma 11.7 (rotation averaging)")


def max_PXt(sections, probs, s_, nu_, grid=1 << 14):
    """sections: list of lists of disjoint arcs (a, len) in T; X_t = {omega : I + t subset of F_omega}, I = [0, nu/(4s))."""
    ell = nu_ / (4 * s_)
    t = np.arange(grid) / grid
    P = np.zeros(grid)
    for arcs, pr in zip(sections, probs):
        ok = np.zeros(grid, bool)
        for a, L in arcs:
            if L >= 1:
                ok[:] = True
                continue
            # I + t subset [a, a+L]  <=>  (t - a) mod 1 in [0, L - ell]
            u = (t - a) % 1.0
            ok |= u <= L - ell + 1e-15
        P += pr * ok
    return P.max(), P.min()


# (i) the constant is attained: F = {theta - U(omega) in [0, L)}, U uniform (discretised to 4096 values), s = 1
L0 = 0.3
U = np.arange(4096) / 4096
mx, mn = max_PXt([[(u, L0)] for u in U], np.full(4096, 1 / 4096), 1, L0)
check("Lemma 11.7 sharp: uniformly rotated arc of length L: max_t P(X_t) = 3L/4 = 3nu/4", abs(mx - 0.75 * L0) < 2e-3 and abs(mn - 0.75 * L0) < 2e-3,
      "max %.5f, min %.5f, 3nu/4 = %.5f" % (mx, mn, 0.75 * L0))
# (ii) random multi-arc sets
worst = np.inf
for trial in range(200):
    s_ = int(rng.integers(1, 7))
    n_om = int(rng.integers(5, 60))
    probs = rng.dirichlet(np.ones(n_om))
    secs = []
    for _ in range(n_om):
        r = int(rng.integers(0, s_ + 1))
        if r == 0:
            secs.append([])
            continue
        cuts = np.sort(rng.random(2 * r))
        scale = rng.choice([1.0, 0.1, 0.01])
        arcs = []
        for i in range(r):
            a, b_ = cuts[2 * i], cuts[2 * i + 1]
            arcs.append((a, (b_ - a) * scale))
        secs.append(arcs)
    nu_ = sum(pr * sum(L for _, L in arcs) for arcs, pr in zip(secs, probs))
    if nu_ <= 1e-6:
        continue
    mx, _ = max_PXt(secs, probs, s_, nu_)
    worst = min(worst, mx / (0.75 * nu_))
check("Lemma 11.7 on 200 random sets (<= s disjoint arcs per section, lengths at three scales)", worst >= 1 - 1e-3,
      "min of max_t P(X_t)/(3nu/4) = %.3f" % worst)

# ------------------------------------------------------------------ Part C
print("Part C. Proof of Theorem 1.7(b) in a finite model: sublevel set E*, arcs, product subset")


grid = np.arange(1 << 13) / (1 << 13)
worst_arcs, worst_ratio, n_tests = -10, np.inf, 0
for trial in range(120):
    Ns = int(rng.integers(1, 7))            # number of signs / frequencies in the window
    k0 = -int(rng.integers(0, Ns))          # window {k0, ..., k0 + Ns - 1} contains 0
    W = np.arange(k0, k0 + Ns)
    a = rng.standard_normal(Ns) + 1j * rng.standard_normal(Ns)
    if rng.random() < 0.3:
        a[rng.integers(0, Ns)] = 0
    if not np.any(a):
        continue
    a /= np.linalg.norm(a)
    pats = np.array(list(itertools.product([1.0, -1.0], repeat=Ns)))
    # random constant depending on the signs and on an independent extra variable (8 values)
    extra = 8
    bvals = (rng.random((len(pats), extra)) * 2 - 1 + 1j * (rng.random((len(pats), extra)) * 2 - 1)) / 20 / math.sqrt(2) * 0.999
    Dg = max(Ns - 1, 1)
    hs, coefs = [], []
    for ip, eps in enumerate(pats):
        for x in range(extra):
            c = a * eps
            c = c.astype(complex)
            if 0 in W:
                c[list(W).index(0)] -= bvals[ip, x]
            coefs.append(c)
            # h(omega, .) is constant iff all autocorrelations at lags m != 0 vanish (the tie case Z of the proof);
            # then use the exact constant, since rounding noise would otherwise fragment {h < tau}
            lags = [abs(np.vdot(c[:Ns - m], c[m:])) for m in range(1, Ns)]
            if Ns == 1 or max(lags) < 1e-13:
                hs.append(np.full(len(grid), float(np.vdot(c, c).real)))
            else:
                hs.append(np.abs(np.polyval(c[::-1], np.exp(2j * pi * grid))) ** 2)
    H = np.array(hs)                         # (patterns*extra) x grid, all equally likely
    for nu_ in [0.02, 0.1, 0.3]:
        tau = np.quantile(H, nu_)
        mx_arcs = 0
        insides = []
        for c, row in zip(coefs, H):
            inside = row < tau
            r = 1 if inside.all() else int(np.sum(inside & ~np.roll(inside, 1)))
            mx_arcs = max(mx_arcs, r)
            insides.append(inside)
        worst_arcs = max(worst_arcs, mx_arcs - Dg)
        # product subset by rotation: I = [0, mu(E*)/(4D)), X_t = {omega: I + t inside the section}
        S = np.array(insides, float)
        mu_E = S.mean()
        if mu_E == 0:
            continue
        ell_cells = max(1, int(math.floor(mu_E / (4 * Dg) * len(grid))))
        # window sums of S over ell cells (circular)
        cs = np.concatenate([S, S[:, :ell_cells]], axis=1).cumsum(axis=1)
        cs = np.concatenate([np.zeros((S.shape[0], 1)), cs], axis=1)
        full = (cs[:, ell_cells:ell_cells + len(grid)] - cs[:, :len(grid)]) >= ell_cells - 0.5
        PX = full.mean(axis=0).max()
        worst_ratio = min(worst_ratio, PX / (0.75 * mu_E))
        n_tests += 1
check("Thm 1.7(b) pipeline: arcs of {|f - b|^2 < tau} per section <= max(N-1,1) (random f, random b, 0 in window)",
      worst_arcs <= 0, "max excess %d over %d (set, nu) tests" % (worst_arcs, n_tests))
check("Thm 1.7(b) pipeline: rotation gives X x I in E*, P(X) >= 3 mu(E*)/4 with m(I) = nu/(4D)", worst_ratio >= 0.99,
      "min ratio %.3f (grid resolution 2^-13)" % worst_ratio)

# ------------------------------------------------------------------ Part D
print("Part D. Section 12 numbers")
for g, claim in [(1 / 16, 7.82), (1 / 64, 11.98)]:
    v = -log(g - math.sin(pi * g) / pi)
    w = log(6 / (pi ** 2 * g ** 3))
    check("one free zero, g = %s: log ratio %.3f, log(6/(pi^2 g^3)) = %.3f, paper %.2f" % (g, v, w, claim),
          abs(round(v, 2) - claim) < 1e-9)


def toeplitz_min(s_, g):
    """lambda_min of the s x s matrix int_{[-g/2,g/2]} e((j-l) theta) d theta (centred arc of length g)."""
    T = np.empty((s_, s_))
    for j in range(s_):
        for l in range(s_):
            m = j - l
            T[j, l] = g if m == 0 else math.sin(pi * m * g) / (pi * m)
    return np.linalg.eigvalsh(T)[0]


atoms = {(2, 1 / 16): 9.21, (4, 1 / 16): 22.08, (2, 1 / 4): 5.08, (4, 1 / 4): 12.30, (3, 1 / 4): 8.60, (3, 1 / 16): 15.57}
for (s_, g), claim in atoms.items():
    lam = min(toeplitz_min(s_, g), g)
    v = log(2 ** s_ / lam)
    check("untwisted atom s=%d, g=%s: log(2^s/lambda_min) = %.3f (paper/code_D %.2f)" % (s_, g, v, claim),
          abs(round(v, 2) - claim) < 1e-9)
# best product sets in the 512-cell model, mu = 2^-e: atom of s signs x arc of mu 2^s 512 cells
best = {}
for e in range(2, 11):
    mu = 2.0 ** -e
    vals = []
    for s_ in range(0, 11):
        cells = int(round(mu * 2 ** s_ * 512))
        if 1 <= cells <= 512:
            g = cells / 512
            lam = min(toeplitz_min(s_, g), g) if s_ >= 1 else g
            vals.append(log(2 ** s_ / lam))
    best[e] = max(vals)
check("largest atom x arc ratio, mu = 2^-2 and 2^-10 (512-cell model): %.2f and %.2f (paper 1.39 and 35.26)" % (best[2], best[10]),
      round(best[2], 2) == 1.39 and round(best[10], 2) == 35.26)
print("      largest atom x arc log ratios, mu = 2^-2..2^-10:", " ".join("%.2f" % best[e] for e in range(2, 11)))
quot = [3.69, 7.21, 11.10, 15.85, 21.01, 27.27, 33.87, 40.89, 44.67]
paper_q = [0.85, 0.94, 0.92, 0.92, 0.89, 0.89, 0.87, 0.85, 0.77]
got = [round(v / log(2 / 2.0 ** -e) ** 2, 2) for v, e in zip(quot, range(2, 11))]
check("arbitrary sets: quotients by log^2(2/mu)", got == paper_q, " ".join("%.2f" % x for x in got))


def digit_alignment(M, d):
    G = np.zeros((d, d), complex)
    for beta in itertools.product([0, 1], repeat=d):  # beta_i = 1/2 * beta[i-1]
        r = [sum(Fr(beta[i - 1], 2) * Fr(1, M ** (i - j)) for i in range(j + 1, d + 1)) for j in range(1, d + 1)]
        eta = np.exp(2j * pi * np.array([float(x) for x in r]))
        G += np.outer(eta, eta.conj())
    G /= 2 ** d
    w = np.linalg.eigvalsh(G)
    return int(np.sum(w < 0.5)), w[-1]


okd, lams = True, {}
for M in [4, 8, 16, 32]:
    for d in [2, 4, 6, 8, 10]:
        cnt, lmax = digit_alignment(M, d)
        okd &= cnt == d - 1
        lams[(M, d)] = lmax
check("digit alignment: exactly d-1 eigenvalues < 1/2 for M in {4,8,16,32}, d in {2,...,10} (exact enumeration)", okd)
check("digit alignment d=10: lambda_max %.3f (M=4), %.3f (M=32); paper 8.82, 9.98" % (lams[(4, 10)], lams[(32, 10)]),
      round(lams[(4, 10)], 2) == 8.82 and round(lams[(32, 10)], 2) == 9.98)
# count of atom rows in the code_D outputs
rows = []
for fn in ["twist_search_out.txt", "twist_search2_out.txt"]:
    txt = open("/workspace/targets/rademacher-exponent/code_D/" + fn).read()
    for m_ in re.finditer(r"N=\s*(\d+) s=(\d) g=1/\s*(\d+) \|\s+([\d.]+) \|\s+([\d.]+)", txt):
        Nn, ss, gg, unt, tw = m_.groups()
        if int(ss) >= 2:
            rows.append((int(ss), int(Nn), int(gg), unt == tw, fn))
    for m_ in re.finditer(r"g=1/\s*(\d+) s=(\d) N=\s*(\d+): untwisted\s+([\d.]+)\s+best twisted\s+([\d.]+)", txt):
        gg, ss, Nn, unt, tw = m_.groups()
        rows.append((int(ss), int(Nn), int(gg), unt == tw, fn))
distinct = sorted(set((r[0], r[1], r[2]) for r in rows))
check("atoms: rows in code_D outputs with s in {2,3,4}: %d (twisted = untwisted in all: %s); distinct (s,N,g): %d"
      % (len(rows), all(r[3] for r in rows), len(distinct)), len(rows) == 44 and all(r[3] for r in rows))
print("      distinct (s, N, g):", distinct)

# ------------------------------------------------------------------ Part E
print("Part E. Proposition 11.21 for q = 2, 3, 4")


def plane(qq):
    if qq in (2, 3):
        add = lambda x, y: (x + y) % qq
        mul = lambda x, y: (x * y) % qq
        els = list(range(qq))
    else:  # GF(4) = {0, 1, w, w^2} as 0,1,2,3 with w^2 = w + 1
        els = [0, 1, 2, 3]
        add = lambda x, y: x ^ y
        logt = {1: 0, 2: 1, 3: 2}
        expt = {0: 1, 1: 2, 2: 3}
        mul = lambda x, y: 0 if x == 0 or y == 0 else expt[(logt[x] + logt[y]) % 3]
    pts = []
    for v in itertools.product(els, repeat=3):
        if v == (0, 0, 0):
            continue
        # normalise: first nonzero coordinate equal to 1
        f = next(x for x in v if x != 0)
        inv = next(y for y in els if mul(f, y) == 1)
        w = tuple(mul(inv, x) for x in v)
        if w not in pts:
            pts.append(w)
    n = len(pts)
    Nm = np.zeros((n, n), int)
    for i, p in enumerate(pts):
        for j, l in enumerate(pts):
            dot = 0
            for x, y in zip(p, l):
                dot = add(dot, mul(x, y))
            Nm[i, j] = dot == 0
    return Nm


def vc_dim(family, ground):
    """family: list of frozensets over ground (list); brute-force VC dimension."""
    best_ = 0
    for k in range(1, 6):
        found = False
        for F0 in itertools.combinations(ground, k):
            F0s = frozenset(F0)
            traces = {fs & F0s for fs in family}
            if len(traces) == 2 ** k:
                found = True
                break
        if found:
            best_ = k
        else:
            break
    return best_


for qq in (2, 3, 4):
    Nm = plane(qq)
    n = Nm.shape[0]
    okq = n == qq * qq + qq + 1 and np.array_equal(Nm @ Nm.T, qq * np.eye(n, dtype=int) + 1) and np.array_equal(Nm.T @ Nm, qq * np.eye(n, dtype=int) + 1)
    lines_as_pts = [frozenset(np.nonzero(Nm[:, j])[0]) for j in range(n)]      # points on line j
    th_family = [frozenset(range(n)) - L for L in lines_as_pts]                 # theta-sections: points off line j
    om_family = [frozenset(range(n)) - frozenset(np.nonzero(Nm[i, :])[0]) for i in range(n)]  # omega-sections: lines not through i
    vth = vc_dim(th_family, list(range(n)))
    vom = vc_dim(om_family, list(range(n)))
    vom0 = vc_dim(om_family + [frozenset()], list(range(n)))
    # max |X||Y| incidence-free, by brute force over point subsets (bitmasks)
    masks = np.array([sum(1 << i for i in L) for L in lines_as_pts], dtype=np.int64)
    best_xy = 0
    allX = np.arange(1 << n, dtype=np.int64)
    pop = np.zeros(1 << n, dtype=np.int64)
    for i in range(n):
        pop += (allX >> i) & 1
    cnt = np.zeros(1 << n, dtype=np.int64)
    for mm in masks:
        cnt += (allX & mm) == 0
    best_xy = int((pop * cnt).max())
    haem = qq * (qq - math.sqrt(qq) + 1) ** 2
    ours = qq * n * n / (qq + 1) ** 2
    check("q=%d: n=%d, NN^T=N^TN=qI+J, VC(theta)=%d, VC(omega nonempty)=%d, VC(omega with empty)=%d" % (qq, n, vth, vom, vom0),
          okq and vth == 2 and vom == 2 and vom0 == 3)
    sharp = (qq == 4 and abs(best_xy - haem) < 1e-9) or qq != 4
    check("q=%d: max |X||Y| incidence-free = %d <= Haemers %.3f <= paper %.3f%s" % (qq, best_xy, haem, ours,
          " (attained: q = 4 is an even power of 2)" if qq == 4 else ""), best_xy <= haem + 1e-9 and haem <= ours and sharp)

print()
print("FAILURES:", len(fails), fails)
