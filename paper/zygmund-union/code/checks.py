"""Exact and randomized checks of elementary statements of the paper (evidence, not proofs).

Integer statements are checked exactly on random finite examples; statements about sets E are
checked with exact Fourier coefficients of unions of arcs, or on fine grids where indicated.

Usage: python3 checks.py > checks.txt   (numpy only, fixed seed)
"""
import math
from collections import Counter
from itertools import combinations

import numpy as np

rng = np.random.default_rng(7)


def R_of(S):
    S = sorted(set(int(x) for x in S))
    c = Counter(a - b for a in S for b in S if a != b)
    return max(c.values()) if c else 0


def report(name, ok, detail):
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {detail}", flush=True)
    assert ok, name


def random_set(M, size):
    return sorted(int(x) for x in rng.choice(M, size=size, replace=False))


def check_constants():
    x = np.linspace(1e-6, 1000, 2_000_001)
    sinc_ok = np.all(1 - np.sin(x) / x >= np.minimum(x * x, 1) / 12 - 1e-15)
    m = np.linspace(1e-4, 1, 100_000)
    beta = m - np.sin(np.pi * m) / np.pi
    beta_ok = np.all(beta >= np.pi ** 2 * m ** 3 / 12 - 1e-15) and np.all(np.diff(beta) > 0)
    q = np.linspace(1.0005, 50, 100_000)
    K0 = 1 + np.ceil(1 / (np.sqrt(q) - 1))
    k0_ok = np.all((K0 / (K0 - 1)) ** 2 <= q * (1 + 1e-12))
    c757 = 73728 / math.pi ** 4
    report("constants", sinc_ok and beta_ok and k0_ok and c757 < 757,
           "1-sinc(x) >= min(x^2,1)/12 on (0,1000]; beta increasing, beta(m) >= pi^2 m^3/12;"
           f" (K0/(K0-1))^2 <= q0; 73728/pi^4 = {c757:.2f} < 757 (Remark 5.2)")


def check_L4(trials=300):
    worst_a = worst_b = 0.0
    for _ in range(trials):
        J = int(rng.integers(1, 4))
        sets = [random_set(400, int(rng.integers(3, 25))) for _ in range(J)]
        R = max(1, max(R_of(S) for S in sets))
        lam = sorted(set().union(*map(set, sets)))
        c = rng.normal(size=len(lam)) + 1j * rng.normal(size=len(lam))
        b = Counter()
        for (x, cx) in zip(lam, c):
            for (y, cy) in zip(lam, c):
                b[x - y] += cx * np.conj(cy)
        l4 = sum(abs(v) ** 2 for v in b.values())
        l2 = float(np.sum(np.abs(c) ** 2))
        worst_b = max(worst_b, math.sqrt(l4) / (J * math.sqrt(1 + R) * l2))
        if J == 1:
            worst_a = max(worst_a, l4 / ((1 + R) * l2 ** 2))
    report("Lemma 2.2", worst_a <= 1 + 1e-12 and worst_b <= 1 + 1e-12,
           f"{trials} random polynomials; max of ||g||_4^4/((1+R)||g||^4) = {worst_a:.3f},"
           f" max of ||f||_4^2/(J(1+R)^(1/2)||f||^2) = {worst_b:.3f}")


def random_arcs(k):
    pts = np.sort(rng.random(2 * k))
    return [(pts[2 * i], pts[2 * i + 1]) for i in range(k)]


def chi_hat(arcs, r):
    r = np.asarray(r, dtype=float)
    return sum((np.exp(-2j * np.pi * r * a) - np.exp(-2j * np.pi * r * b)) / (2j * np.pi * r)
               for a, b in arcs)


def check_arcs_fourier(trials=300):
    worst_s = worst_k = worst_tail = 0.0
    r = np.arange(1, 4001)
    for _ in range(trials):
        k = int(rng.integers(1, 9))
        arcs = random_arcs(k)
        m = sum(b - a for a, b in arcs)
        h = np.abs(chi_hat(arcs, r))
        worst_s = max(worst_s, h.max() / min(math.sin(math.pi * m) / math.pi, m, 1 - m))
        worst_k = max(worst_k, np.max(h * np.pi * r / k))
        for L in (1, 5, 40, 300):
            hl = h[:L] ** 2
            err2 = 2 * np.sum((r[:L] / (L + 1)) ** 2 * hl) + (m - m * m - 2 * np.sum(hl))
            worst_tail = max(worst_tail, err2 / (4 * k * k / (math.pi ** 2 * L)))
    mm = np.linspace(0.001, 0.999, 999)[:, None]
    rr = np.arange(1, 2001)[None, :]
    arc_ok = np.all(np.abs(np.sin(np.pi * rr * mm)) / (np.pi * rr)
                    <= np.sin(np.pi * mm) / np.pi + 1e-15)
    report("Lemma 2.3(a), Lemma 6.1(c), Remark 6.2",
           worst_s <= 1 + 1e-9 and worst_k <= 1 + 1e-9 and worst_tail <= 1 + 1e-9 and arc_ok,
           f"{trials} random unions of k <= 8 arcs, |r| <= 4000; max s(E)/min(sin(pi m)/pi, m, 1-m)"
           f" = {worst_s:.3f}; max |hat chi_E(r)| pi|r|/k = {worst_k:.3f}; max"
           f" ||chi_E - sigma_L chi_E||^2/(4k^2/(pi^2 L)) = {worst_tail:.3f} (exact, Parseval);"
           " single arcs: |hat chi_E(r)| <= sin(pi m)/pi")


def check_glue(trials=200):
    for _ in range(trials):
        J = int(rng.integers(2, 6))
        blocks, Ls = [], []
        for _ in range(J):
            L = int(rng.integers(2, 40))
            blocks.append([int(a) for a in rng.choice(np.arange(1, L + 1),
                                                      size=int(rng.integers(1, min(L, 12) + 1)),
                                                      replace=False)])
            Ls.append(L)
        R = max(1, max(R_of(A) for A in blocks))
        D = [1]
        for j in range(J - 1):
            D.append(2 * D[-1] * Ls[j] + 1)
        if R_of([D[j] * a for j in range(J) for a in blocks[j]]) > R:
            report("Lemma 4.1", False, "counterexample found")
    report("Lemma 4.1", True, f"{trials} random block sequences: R(union of D_j A_j) <= max(R(A_j), 1)")


def check_example():
    js, t = [], 1
    while len(js) < 45:
        js.extend(range(1, t + 1))
        t += 1
    js = js[:45]
    N = [5]
    for k in range(1, len(js)):
        N.append(4 * (N[-1] + js[k - 1]) + 1)
    ok = all(js[k] < N[k] / 4 for k in range(len(N)))
    L1, L2 = N, [N[k] + js[k] for k in range(len(N))]
    K = max(Counter(L1[l] - L2[k] for l in range(len(N)) for k in range(len(N)) if l != k).values())
    R1, R2, Ru = R_of(L1), R_of(L2), R_of(L1 + L2)
    report("Example 5.4", ok and R1 <= 1 and R2 <= 1 and K <= 1 and not set(L1) & set(L2),
           f"45 terms: R(Lambda_1) = {R1}, R(Lambda_2) = {R2}, K_phi = {K},"
           f" R(Lambda_1 u Lambda_2) = {Ru} (grows with the number of terms)")


def anchored_counts(L1, L2, phi):
    """K_phi, max R of the clusters {l} u phi^{-1}(l), and max of the cross-cluster multiplicity N'."""
    K = Counter(l - lp for l in L1 for lp in L2 if phi[lp] != l)
    Kphi = max(K.values()) if K else 0
    clusters = {l: [l] for l in L1}
    for lp in L2:
        clusters[phi[lp]].append(lp)
    cid = {x: l for l, C in clusters.items() for x in C}
    allx = L1 + L2
    Np = Counter(x - y for x in allx for y in allx if x != y and cid[x] != cid[y])
    return Kphi, max(R_of(C) for C in clusters.values()), (max(Np.values()) if Np else 0)


def check_anchored(trials=150):
    worst = 0
    for _ in range(trials):
        L1 = random_set(3000, int(rng.integers(5, 30)))
        L2 = sorted(set(random_set(3000, int(rng.integers(5, 30)))) - set(L1))
        R = max(1, R_of(L1), R_of(L2))
        if rng.random() < 0.5:
            phi = {lp: L1[int(rng.integers(len(L1)))] for lp in L2}
        else:
            phi = {lp: min(L1, key=lambda l: (abs(l - lp), l)) for lp in L2}
        Kphi, Rc, Np = anchored_counts(L1, L2, phi)
        if Rc > R + 2 or Np > 2 * R + 2 * Kphi:
            report("Theorem 1.3 counts", False, "counterexample found")
        worst = max(worst, Np - 2 * R - 2 * Kphi)
    report("Theorem 1.3 counts", True, f"{trials} random anchored unions: R(C_lambda) <= R + 2 and"
           " N'(r) <= 2R + 2K_phi")


def check_heavy(trials=150):
    for _ in range(trials):
        base = random_set(500, int(rng.integers(5, 20)))
        L1 = base
        shifts = [int(s) for s in rng.integers(1, 60, size=int(rng.integers(1, 4)))]
        L2 = sorted({b + shifts[int(rng.integers(len(shifts)))] for b in base} - set(L1))
        R = max(1, R_of(L1), R_of(L2))
        rho = Counter(lp - l for l in L1 for lp in L2)
        K = int(rng.integers(0, 4))
        H = sorted(r for r, v in rho.items() if v > K)
        T = len(H)
        phi = {}
        for lp in L2:
            Hl = [r for r in H if lp - r in set(L1)]
            phi[lp] = lp - min(Hl) if Hl else L1[0]
        Kphi = anchored_counts(L1, L2, phi)[0]
        if Kphi > K + R * T:
            report("Corollary 5.3", False, "counterexample found")
    report("Corollary 5.3", True, f"{trials} random examples: K_phi <= K + RT for the anchoring of the proof")


def check_translates(trials=150):
    for _ in range(trials):
        Gam = random_set(2000, int(rng.integers(4, 25)))
        R = max(1, R_of(Gam))
        J = int(rng.integers(1, 5))
        s = [int(x) for x in rng.integers(-10 ** 6, 10 ** 6, size=J)]
        if rng.random() < 0.5:
            s = [int(x) for x in rng.integers(-5, 6, size=J)]
        U = sorted({g + sj for g in Gam for sj in s})
        Lam = [x for x in U if rng.random() < 0.8]
        jl = {x: min(j for j in range(J) if x - s[j] in set(Gam)) for x in Lam}
        gam = {x: x - s[jl[x]] for x in Lam}
        sizes = Counter(gam.values())
        Np = Counter(x - y for x in Lam for y in Lam if x != y and gam[x] != gam[y])
        if max(sizes.values()) > J or (Np and max(Np.values()) > J * J * R):
            report("Theorem 1.2 counts", False, "counterexample found")
    report("Theorem 1.2 counts", True, f"{trials} random examples: clusters have <= J elements and"
           " N'(r) <= J^2 R")


def lacunary(q0, n, start):
    out = [start]
    while len(out) < n:
        out.append(int(math.ceil(out[-1] * q0)) + int(rng.integers(0, 3)))
    return out


def check_lacunary(trials=40):
    lines = []
    for q0 in (1.05, 1.3, 2.0, 3.0):
        R0 = math.floor(1 + math.log(q0 / (q0 - 1)) / math.log(q0))
        K0 = 1 + math.ceil(1 / (math.sqrt(q0) - 1))
        Rp = 2 * R0 + 4 * (1 + math.log(K0) / math.log(q0))
        Kb = 1 + math.log((3 * q0 - 1) / (q0 - 1)) / math.log(q0)
        mx = [0, 0, 0]
        for _ in range(trials):
            n = 70 if q0 < 1.2 else 30
            L1 = lacunary(q0, n, int(rng.integers(1, 30)))
            S1 = set(L1)
            cand = {x + int(rng.integers(-3, 4)) * max(1, x // int(rng.integers(5, 60)))
                    for x in L1 if rng.random() < 0.7}
            cand |= set(lacunary(q0, n // 2, int(rng.integers(1, 30))))
            L2 = []
            for x in sorted(cand):
                if x > 0 and x not in S1 and (not L2 or x >= q0 * L2[-1]):
                    L2.append(x)
            close = [(a, b) for a in L1 for b in L2 if abs(a - b) * K0 < max(a, b)]
            deg = Counter([a for a, _ in close] + [b for _, b in close])
            if (R_of(L1) > R0 or R_of(L2) > R0 or (deg and max(deg.values()) > 1)):
                report("Corollary 1.4", False, f"q0 = {q0}: counterexample found")
            cid = {x: ("s", x) for x in L1 + L2}
            for a, b in close:
                cid[a] = cid[b] = ("p", a)
            allx = L1 + L2
            Np = Counter(x - y for x in allx for y in allx if x != y and cid[x] != cid[y])
            phi = {lp: min(L1, key=lambda l: (abs(l - lp), l)) for lp in L2}
            Kphi = anchored_counts(L1, L2, phi)[0]
            mx = [max(mx[0], max(R_of(L1), R_of(L2))), max(mx[1], max(Np.values())), max(mx[2], Kphi)]
            if max(Np.values()) > Rp or Kphi > Kb:
                report("Corollary 1.4", False, f"q0 = {q0}: counterexample found")
        lines.append(f"q0 = {q0}: max R = {mx[0]} <= R0 = {R0}, max N' = {mx[1]} <= R'(q0) = {Rp:.2f},"
                     f" max K_phi = {mx[2]} <= {Kb:.2f}")
    report("Corollary 1.4 and Remark 5.5", True, f"{trials} random pairs per q0; close pairs form a"
           " matching; " + "; ".join(lines))


def check_scale(trials=150):
    for _ in range(trials):
        L1 = random_set(3000, int(rng.integers(10, 60)))
        L2 = sorted(set(random_set(3000, int(rng.integers(10, 60)))) - set(L1))
        R = max(1, R_of(L1), R_of(L2))
        L = int(rng.integers(1, 30))
        B1 = {x for x in L1 if any(0 < abs(x - y) <= 2 * L for y in L1)}
        B2 = {x for x in L2 if any(0 < abs(x - y) <= 2 * L for y in L2)}
        L0 = [x for x in L1 + L2 if x not in B1 | B2]
        deg, cross = Counter(), True
        for x, y in combinations(L0, 2):
            if abs(x - y) <= L:
                cross &= (x in L1) != (y in L1)
                deg[x] += 1
                deg[y] += 1
        if len(B1 | B2) > 8 * L * R or not cross or (deg and max(deg.values()) > 1):
            report("Lemma 6.1(a),(b)", False, "counterexample found")
    report("Lemma 6.1(a),(b)", True, f"{trials} random examples: #B <= 8LR, and the close pairs in"
           " Lambda^0 are cross pairs forming a matching")


def psi(arcs, s):
    """mu(G minus (G+s)) for G a union of disjoint arcs [a,b] in [0,1) and s an array in [0,1)."""
    m = sum(b - a for a, b in arcs)
    inter = np.zeros_like(s)
    for a, b in arcs:
        for c, d in arcs:
            for w in (-1.0, 0.0):
                inter += np.maximum(0.0, np.minimum(b, d + s + w) - np.maximum(a, c + s + w))
    return m - inter


def check_arc_steps(trials=200):
    worst_a, worst_b = 0.0, np.inf
    for _ in range(trials):
        k = int(rng.integers(1, 7))
        arcs = random_arcs(k)
        m = sum(b - a for a, b in arcs)
        s0 = m / (2 * k)
        grid = np.linspace(s0 / 4000, s0, 4000)
        vals = psi(arcs, grid)
        worst_a = max(worst_a, float(np.max(vals / (k * grid))))
        bound = min(math.pi ** 2 * m * m / k ** 2, 1) * m * (1 - m) / 12
        worst_b = min(worst_b, float(vals.max() / bound))
        Et = 1 - m
        P = int(rng.integers(1, 3 * k + 2))
        gamma = float(rng.uniform(0.001, 0.125))
        cuts = np.arange(P + 1) / P
        inG = [sum(max(0.0, min(b, cuts[i + 1]) - max(a, cuts[i])) for a, b in arcs) for i in range(P)]
        white = [g >= gamma / P for g in inG]
        GminusW = sum(g for g, w in zip(inG, white) if not w)
        if GminusW > gamma * Et / (1 - gamma) + 1e-12:
            report("Theorem 1.5, Step 3", False, "counterexample found")
    report("Theorem 1.5, Steps 2-3", worst_a <= 1 + 1e-9 and worst_b >= 1,
           f"{trials} random unions of k <= 6 arcs (exact psi_G on a grid of 4000 points):"
           f" max psi_G(s)/(ks) = {worst_a:.3f}; min over G of max_(0,s0] psi_G / bound of Step 2(b)"
           f" = {worst_b:.3f}; mu(G minus W) <= gamma mu(E~)/(1-gamma) for random partitions")


def check_sublevel(trials=100):
    worst = 0.0
    G = 1 << 16
    x = np.arange(G) / G
    for _ in range(trials):
        N = int(rng.integers(1, 40))
        lam = random_set(N + 1, int(rng.integers(2, N + 2)))
        c = rng.normal(size=len(lam)) + 1j * rng.normal(size=len(lam))
        a = np.zeros(G, complex)
        a[lam] = c
        u = np.abs(np.fft.ifft(a) * G) ** 2
        m = float(rng.uniform(0.05, 0.95))
        thr = np.quantile(u, m)
        low = u <= thr
        runs = int(np.sum(low & ~np.roll(low, 1)))
        worst = max(worst, runs / N)
    report("Theorem 1.7 (extremal sets)", worst <= 1,
           f"{trials} random polynomials with at least two frequencies in [0, N], N < 40, grid 2^16:"
           " the sublevel set"
           f" of |f|^2 of measure m has at most N components (max ratio {worst:.2f})")


if __name__ == "__main__":
    check_constants()
    check_L4()
    check_arcs_fourier()
    check_glue()
    check_example()
    check_translates()
    check_anchored()
    check_heavy()
    check_lacunary()
    check_scale()
    check_arc_steps()
    check_sublevel()
    print("all checks passed")
