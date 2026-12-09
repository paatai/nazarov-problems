"""Independent spot checks for version 2 of main.tex (paper audit 2, version 2).

Single-threaded; standard library, numpy, mpmath. Run:
    OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 check_audit2.py > check_audit2.txt
Written from the statements in the paper, without reusing code/check_v2.py.
"""
import math
import random
import sys
from fractions import Fraction as Fr
from itertools import product

import numpy as np
from mpmath import mp, mpf, quad, exp as mexp, log as mlog, gamma as mgamma, inf as minf

FAIL = []


def report(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------------------
# Exact interval arithmetic on T = [0,1) for finite unions of half-open intervals.
# ---------------------------------------------------------------------------
def normalize(ivs):
    """Sorted disjoint union of half-open intervals [a,b) inside [0,1), from arbitrary arcs (a,len)."""
    pieces = []
    for a, b in ivs:
        if b <= a:
            continue
        pieces.append((a, b))
    pieces.sort()
    out = []
    for a, b in pieces:
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def arc(a, ln):
    """Half-open arc [a, a+ln) mod 1 as a list of intervals in [0,1); 0 <= a < 1, 0 <= ln <= 1."""
    if ln >= 1:
        return [(Fr(0), Fr(1))]
    b = a + ln
    if b <= 1:
        return [(a, b)]
    return [(a, Fr(1)), (Fr(0), b - 1)]


def shift(G, s):
    out = []
    for a, b in G:
        out += arc((a + s) % 1, b - a)
    return normalize(out)


def measure(G):
    return sum((b - a for a, b in G), Fr(0))


def inter(G, H):
    i = j = 0
    out = []
    while i < len(G) and j < len(H):
        a = max(G[i][0], H[j][0])
        b = min(G[i][1], H[j][1])
        if a < b:
            out.append((a, b))
        if G[i][1] < H[j][1]:
            i += 1
        else:
            j += 1
    return out


def lemma81_terms(G, N, s, gam, bet):
    """Return (lhs, rhs_full, rhs_N1) for one section G (the integrand of Lemma 8.1)."""
    lhs = measure(G) - measure(inter(shift(G, s), G))
    mG = measure(G)
    W_minus_G = EBg = EBb = Fr(0)
    for i in range(N):
        J = [(Fr(i, N), Fr(i + 1, N))]
        c = measure(inter(G, J))
        if c >= gam * Fr(1, N):
            W_minus_G += Fr(1, N) - c
        else:
            EBg += c
        if c < bet * Fr(1, N):
            EBb += c
    rhs = W_minus_G + EBg + EBb + s * N / bet * mG
    rhs1 = W_minus_G + EBg
    return lhs, rhs, rhs1


def random_section(rng, den):
    kind = rng.randrange(4)
    ivs = []
    if kind == 0:  # a few random arcs
        for _ in range(rng.randrange(1, 8)):
            a = Fr(rng.randrange(den), den)
            ln = Fr(rng.randrange(1, den // rng.choice([2, 5, 20, 100]) + 2), den)
            ivs += arc(a, ln)
    elif kind == 1:  # many short arcs (dust)
        for _ in range(rng.randrange(5, 40)):
            a = Fr(rng.randrange(den), den)
            ivs += arc(a, Fr(rng.randrange(1, 4), den))
    elif kind == 2:  # periodic set {q theta} >= eta, possibly intersected with an arc
        q = rng.choice([2, 3, 5, 7, 11])
        eta = Fr(rng.randrange(1, 9), 10)
        for k in range(q):
            ivs.append((Fr(k, q) + eta / q, Fr(k + 1, q)))
        if rng.random() < 0.5:
            A = arc(Fr(rng.randrange(den), den), Fr(rng.randrange(1, den), den))
            return inter(normalize(ivs), normalize(A))
    else:  # empty or full
        ivs = [] if rng.random() < 0.5 else [(Fr(0), Fr(1))]
    return normalize(ivs)


def check_lemma81_continuous():
    rng = random.Random(2024)
    viol = viol1 = 0
    eq_cases = 0
    worst = Fr(0)
    trials = 3000
    for _ in range(trials):
        den = rng.choice([97, 389, 997, 1009])
        P = rng.randrange(1, 4)
        weights = [Fr(rng.randrange(1, 10)) for _ in range(P)]
        tot = sum(weights)
        weights = [w / tot for w in weights]
        secs = [random_section(rng, den) for _ in range(P)]
        N = rng.randrange(1, 25)
        sden = rng.choice([7, 13, 101, 1000003])
        s = Fr(rng.randrange(0, sden + 1), sden) / N  # 0 <= s <= 1/N
        gam = Fr(rng.randrange(1, 101), 100)
        bet = Fr(rng.randrange(1, 101), 100)
        L = R = R1 = Fr(0)
        for w, G in zip(weights, secs):
            l, r, r1 = lemma81_terms(G, N, s, gam, bet)
            L += w * l
            R += w * r
            R1 += w * r1
        if L > R:
            viol += 1
        if R > 0:
            worst = max(worst, L / R)
            eq_cases += (L == R)
        if N == 1 and L > R1:
            viol1 += 1
        # the N = 1 form, for the same sections and an arbitrary shift s in [0, 1]
        s1 = Fr(rng.randrange(0, 1001), 1000)
        L1 = R1b = Fr(0)
        for w, G in zip(weights, secs):
            l, _, r1 = lemma81_terms(G, 1, s1, gam, bet)
            L1 += w * l
            R1b += w * r1
        if L1 > R1b:
            viol1 += 1
    report("Lemma 8.1, exact rational arithmetic, non-aligned arcs, 1-3 atoms, N in [1,24], s in [0,1/N]", viol == 0,
           f"{trials} configurations, {viol} violations, max LHS/RHS = {float(worst):.4f}, equalities = {eq_cases}")
    report("Lemma 8.1, N = 1 form (no beta and leak terms), same sections, arbitrary s in [0,1]", viol1 == 0,
           f"{trials} configurations (+ the N = 1 cases above), {viol1} violations")


def check_lemma81_exhaustive():
    """All subsets of Z/K (unions of cells), all N | K, all s in cells 0..K/N, all thresholds (classes)."""
    total = viol = 0
    tight = 0
    for K in (4, 6, 8, 9, 10, 12):
        subsets = np.array(list(product([0, 1], repeat=K)), dtype=np.int64)  # 2^K x K
        sizes = subsets.sum(axis=1)
        for N in [d for d in range(1, K + 1) if K % d == 0]:
            lenJ = K // N
            cnt = subsets.reshape(len(subsets), N, lenJ).sum(axis=2)  # cells of G in each interval
            # f(gamma) = m(W\G) + m(G cap B_gamma) over gamma = c/lenJ, c = 1..lenJ (all classes); cell units
            fmin = None
            for c in range(1, lenJ + 1):
                white = cnt >= c
                f = np.where(white, lenJ - cnt, cnt).sum(axis=1)
                fmin = f if fmin is None else np.minimum(fmin, f)
            for s in range(0, lenJ + 1):
                shifted = np.roll(subsets, s, axis=1)
                lhs = (shifted & (1 - subsets)).sum(axis=1)
                ok = np.ones(len(subsets), dtype=bool)
                exact_tight = np.zeros(len(subsets), dtype=bool)
                for c in range(1, lenJ + 1):  # beta = c/lenJ (the largest beta of its class)
                    g = np.where(cnt < c, cnt, 0).sum(axis=1)
                    # need lhs - fmin <= g + s*|G|/c  <=>  c*(lhs - fmin - g) <= s*|G|
                    val = c * (lhs - fmin - g)
                    ok &= val <= s * sizes
                    exact_tight |= (val == s * sizes)
                if N == 1:
                    ok &= lhs <= fmin
                total += len(subsets)
                viol += int((~ok).sum())
                tight += int(exact_tight.sum())
    report("Lemma 8.1, exhaustive: all subsets of Z/K (K = 4,6,8,9,10,12), all N | K, all shifts s <= 1/N on the grid, all threshold classes",
           viol == 0, f"{total} (set, N, s) cases, {viol} violations, {tight} cases with equality for some beta")


def check_remark82():
    ok = True
    # (i) N = 1, E = Omega x [0,1/2), s = 1/2, gamma <= 1/2
    G = [(Fr(0), Fr(1, 2))]
    for gam in (Fr(1, 100), Fr(1, 3), Fr(1, 2)):
        l, r, r1 = lemma81_terms(G, 1, Fr(1, 2), gam, Fr(1))
        ok &= (l == r1 == Fr(1, 2))
    # (ii) N even, alternating intervals, gamma = beta = 1
    for N in (2, 4, 10, 32):
        G = normalize([(Fr(i, N), Fr(i + 1, N)) for i in range(0, N, 2)])
        for s in (Fr(0), Fr(1, 3 * N), Fr(1, N)):
            l, r, _ = lemma81_terms(G, N, s, Fr(1), Fr(1))
            ok &= (l == r == s * N / 2)
    report("Remark 8.2(a): both equality cases as stated (exact)", ok)
    # extra: E = Omega x J_0 with gamma = beta = 1 gives equality for every N >= 2, odd N included
    ok2 = True
    for N in (2, 3, 5, 7, 9, 15):
        G = [(Fr(0), Fr(1, N))]
        for s in (Fr(0), Fr(1, 7 * N), Fr(1, N)):
            l, r, _ = lemma81_terms(G, N, s, Fr(1), Fr(1))
            ok2 &= (l == r == s)
    report("Remark 8.2(a), auditor's extra example: E = Omega x J_0, gamma = beta = 1, equality for N = 2, 3, 5, 7, 9, 15 (exact)", ok2)


# ---------------------------------------------------------------------------
# End-to-end test of the dichotomy of Lemma 8.3 with a toy order n (n = 6), on cell sets of Z/K.
# Only the measure-theoretic part is tested: given s0 with Delta_{s0}(E) >= x/(2n), tau = s0/n, the grid
# N = floor(1/(M_n tau)) (or N = 1), gamma_n = n^-3: case (C) beta_E <= x/(16n) => mu(W_{gamma_n} \ E) >= x/(4n);
# case (S) => mu(W_{x^2} \ E) >= x. Needs 32 n x <= 1 and n^3 - 1 >= 32 n, which hold for n = 6, x <= 1/192.
# ---------------------------------------------------------------------------
def meas_cells_in(Gcum, K, a, b):
    """Measure of (cell set with cumulative counts Gcum) intersected with [a,b), a<b in [0,1], exactly."""
    def F(t):  # measure of G cap [0,t)
        pos = t * K
        k = math.floor(pos)
        if k >= K:
            return Fr(int(Gcum[K]), K)
        frac = pos - k
        full = Fr(int(Gcum[k]), K)
        part = frac * Fr(int(Gcum[k + 1] - Gcum[k]), K) if frac else Fr(0)
        return full + part
    return F(b) - F(a)


def check_dichotomy():
    rng = random.Random(99)
    n = 6
    Mn = 8 * n**5
    gn = Fr(1, n**3)
    K = 2**16
    tested = {"C": 0, "S": 0}
    bad = 0
    for trial in range(240):
        P = rng.randrange(1, 4)
        wts = [Fr(1, P)] * P
        secs = []
        for _ in range(P):
            G = np.zeros(K, dtype=np.int64)
            # short blocks with many boundaries, either concentrated in a window or spread over T
            win = rng.choice([rng.randrange(300, 4000), rng.randrange(300, 4000), K])
            a0 = rng.randrange(K)
            for _ in range(rng.randrange(10, 40)):
                a = a0 + rng.randrange(win)
                G[(a + np.arange(rng.randrange(1, 8))) % K] = 1
            # dust in a few regions (sparse intervals)
            for _ in range(rng.choice([0, 0, rng.randrange(1, 6)])):
                a = rng.randrange(K)
                span = rng.randrange(2000, 20000)
                k = rng.randrange(1, 40)
                idx = (a + np.array([rng.randrange(span) for _ in range(k)])) % K
                G[idx] = 1
            secs.append(G)
        x = sum(w * Fr(int(G.sum()), K) for w, G in zip(wts, secs))
        if not (0 < x <= Fr(1, 32 * n)):
            continue
        # least grid shift s0 (in cells) with Delta >= x/(2n)
        s0c = None
        for sc in range(1, K // (2 * n)):
            D = sum(w * Fr(int((np.roll(G, sc) & (1 - G)).sum()), K) for w, G in zip(wts, secs))
            if D >= x / (2 * n):
                s0c, Delta = sc, D
                break
        if s0c is None:
            continue
        s0 = Fr(s0c, K)
        tau = s0 / n
        if Mn * tau <= 1:
            N = math.floor(1 / (Mn * tau))
        else:
            N = 1
        M = 1 / (N * tau)
        assert s0 <= Fr(1, N) and (N == 1 or M >= Mn)
        cums = [np.concatenate(([0], np.cumsum(G))) for G in secs]
        # densities per interval
        betaE = Fr(0)
        WminusE_gn = Fr(0)
        WminusE_x2 = Fr(0)
        for w, Gc in zip(wts, cums):
            for i in range(N):
                c = meas_cells_in(Gc, K, Fr(i, N), Fr(i + 1, N))
                if c < gn * Fr(1, N):
                    betaE += w * c
                else:
                    WminusE_gn += w * (Fr(1, N) - c)
                if c >= x * x * Fr(1, N):
                    WminusE_x2 += w * (Fr(1, N) - c)
        if betaE <= x / (16 * n):
            tested["C"] += 1
            bad += not (WminusE_gn >= x / (4 * n))
        else:
            tested["S"] += 1
            bad += not (WminusE_x2 >= x)
    report("Lemma 8.3 dichotomy, end to end with toy n = 6 on Z/2^16 (cases (C) and (S), exact)", bad == 0 and tested["C"] > 0 and tested["S"] > 0,
           f"case (C): {tested['C']} sets, case (S): {tested['S']} sets, {bad} failures")


# ---------------------------------------------------------------------------
# Constants of Section 8 (independent implementation), and a dynamic-programming run of Proposition 8.4.
# ---------------------------------------------------------------------------
def log1pexp(a):
    return a + math.log1p(math.exp(-a)) if a > 30 else math.log1p(math.exp(a))


def logK(L, B, CW, C2, sparse):
    n = math.ceil(B * L)
    lx = L - math.log(12)  # log(1/x)
    logY = (2 * n + 1) * (math.log(16) + 5 * math.log(n)) + 4 * n * (math.log(C2) + math.log(n)) + math.log(4 * (n + 1)) + lx
    logX = (2 * n + 1) * (math.log(CW) + (2 * lx if sparse else 3 * math.log(n)))
    # log(1 + X(1 + Y))
    return log1pexp(logX + log1pexp(logY))


def C5(B, CW, C2):
    return B * (5 * math.log(CW) + 8 * math.log(C2) + 48 * math.log(2 * B) + 62) + math.log(48 * B) + 2


def xstar(B):
    lo, hi = 1e-200, 1e-2
    for _ in range(400):
        mid = math.sqrt(lo * hi)
        if 64 * B * mid * math.log(12 / mid) <= 1:
            lo = mid
        else:
            hi = mid
    return lo


def check_constants8():
    ok = 64 * 2000 * 4.5e-7 * math.log(12 / 4.5e-7) <= 1 and math.log(12 / 4.5e-7) >= 2 * math.e
    worst = [0.0, 0.0]
    for B in (2000, 3000, 10**4):
        Ls = math.log(12 / xstar(B))
        for CW, C2 in ((1, 1), (5, 50), (10**3, 1), (10**6, 10**6)):
            c5 = C5(B, CW, C2)
            for L in np.geomspace(Ls, 1e7, 4000):
                worst[0] = max(worst[0], logK(L, B, CW, C2, False) / (c5 * L * math.log(L)))
                worst[1] = max(worst[1], logK(L, B, CW, C2, True) / (c5 * L * L))
    ok = ok and worst[0] <= 1 and worst[1] <= 1
    # elementary numbers
    ok = ok and 2 * 3.6**3 <= 94 and 2 * 3.6**2 <= 26 and 3 * 3.6**2 < 39 and math.log(12) / math.log(2) <= 3.6
    ok = ok and all(math.ceil(math.log(2) / math.log1p(1 / (4 * n))) <= 4 * n - 1 for n in range(2, 300000))
    report("Lemma 8.3 constants (B in {2000,3000,1e4}, several C_W, C_2, L up to 1e7); x_* = 4.5e-7; 94, 26, 39, 3.6; J <= 4n - 1",
           ok, f"max log K_C/(C_5 L log L) = {worst[0]:.3f}, max log K_S/(C_5 L^2) = {worst[1]:.3f}")


def check_dp():
    """Maximal solution of the recursion of Proposition 8.4 on a grid in u = L(x), compared with F of Prop 8.5."""
    B, CW, C2, Lam = 2000, 1.0, 1.0, 0.0
    c5 = C5(B, CW, C2)
    c6 = max(1.0, B * c5 / 0.29)
    Ls = math.log(12 / xstar(B))
    Lmax = Ls + 3.0
    nmax = math.ceil(B * Lmax)
    h = 1.0 / (6.0 * nmax)  # smaller than every psi-step log(1 + 1/(4n)) >= 1/(5n)
    npts = int((Lmax - Ls) / h) + 2
    G = np.empty(npts)
    worst_ratio = 0.0
    min_gap = float("inf")
    for i in range(npts):
        u = Ls + i * h
        if i == 0:
            G[0] = max(Lam, u - math.log(4))  # x = x_*: log D(x_*) = Lambda_* (here 0); log(3/x) = u - log 4
        n = math.ceil(B * u)
        cands = [Lam, u - math.log(4)]
        up = u - math.log1p(1 / (4 * n))  # L(psi(x)), rounded up to the grid (G is non-decreasing in u)
        j = math.ceil((up - Ls) / h)
        cands.append(logK(u, B, CW, C2, False) + (G[j] if j >= 0 else Lam))
        u2 = u - math.log(2)
        j2 = math.ceil((u2 - Ls) / h)
        cands.append(logK(u, B, CW, C2, True) + (G[j2] if j2 >= 0 else Lam))
        G[i] = max(cands + ([G[i - 1]] if i else []))
        if i % 997 == 0 or i == npts - 1:
            F = Lam + c6 * u**3 * math.log(u)
            worst_ratio = max(worst_ratio, G[i] / F)
            min_gap = min(min_gap, F - G[i])
    report("Proposition 8.5 vs the maximal solution of the recursion of Prop. 8.4 (grid DP, B = 2000, C_W = C_2 = 1, Lambda_* = 0, L in [L(x_*), L(x_*)+3])",
           worst_ratio <= 1, f"{npts} grid points; max DP/F = {worst_ratio:.4f}")


# ---------------------------------------------------------------------------
# Corollary 1.5(b), (c): the constants c = min{log 2, C^(-1/3)} and C' = 2 A_2.
# ---------------------------------------------------------------------------
def check_cor15():
    ok = True
    for C in (1.0, 50.0, 1e6, 1e15):
        c = min(math.log(2), C ** (-1 / 3))
        for lam in np.geomspace(1.0, 1e30, 400):
            # smallest Lambda >= log 2 with 2 lam <= C Lambda^3 max{1, log Lambda}
            g = lambda Lm: C * Lm**3 * max(1.0, math.log(Lm)) - 2 * lam
            lo, hi = math.log(2), max(math.log(2), 10 * lam + 10)
            if g(lo) >= 0:
                Lmin = lo
            else:
                for _ in range(200):
                    mid = (lo + hi) / 2
                    if g(mid) >= 0:
                        hi = mid
                    else:
                        lo = mid
                Lmin = hi
            u = (lam / math.log(math.e + lam)) ** (1 / 3)
            ok &= Lmin >= c * u * (1 - 1e-12)
    report("Corollary 1.5(b): 2 lam <= C Lam^3 max{1,log Lam} implies Lam >= c (lam/log(e+lam))^(1/3), C in {1,50,1e6,1e15}", ok)
    mp.dps = 30
    ok = True
    details = []
    for C in (1.0, 1e6):
        c = min(math.log(2), C ** (-1 / 3))
        A2 = 1.0
        while 12 * (4 + math.log(math.e + A2**3)) ** (1 / 3) > c * A2:
            A2 *= 1.01
        for p in (1, 2, 5, 20):
            tail = lambda lam: p * lam ** (p - 1) * min(mpf(1), 2 * mexp(-c * (lam / mlog(mp.e + lam)) ** (mpf(1) / 3)))
            pts = [0, 1] + [mpf(10) ** k for k in range(1, 400, 3)]
            val = quad(tail, pts)
            bound = 3 * (A2 * p) ** (3 * p) * mlog(mp.e + p) ** p
            ok &= val <= bound
            details.append(f"C={C:g},p={p}: {float(val / bound):.2e}")
    report("Corollary 1.5(c): int h^p <= 3 (A_2 p)^{3p} log^p(e+p) with the tail bound of (b) (numerical quadrature)", ok, "; ".join(details[:4]))


# ---------------------------------------------------------------------------
# Section 9: progressions in unions of arcs (exact, non-aligned), constants C_7 and C_8.
# ---------------------------------------------------------------------------
def check_arcs():
    rng = random.Random(5)
    bad = 0
    tests = 0
    for _ in range(400):
        den = rng.choice([101, 997])
        ell = Fr(rng.randrange(2, 40), den)
        n = rng.choice([1, 2, 3, 5, 8])
        ivs = []
        for _ in range(rng.randrange(1, 6)):
            a = Fr(rng.randrange(den), den)
            ivs += arc(a, min(Fr(1), ell + Fr(rng.randrange(0, 60), den)))
        G = normalize(ivs)
        # merge a wrap-around component [0,b) U [a,1) is fine: the claim is per connected component on T
        for t in (ell / (2 * n), ell / (2 * n) * Fr(rng.randrange(1, 1000), 1000)):
            A = G
            for k in range(1, n + 1):
                A = inter(A, shift(G, (-k * t) % 1))
            tests += 1
            bad += 2 * measure(A) < measure(G)
    report("Corollary 9.2: m(cap_{k<=n}(G - kt)) >= m(G)/2 for unions of arcs of length >= ell, 0 < t <= ell/(2n) (exact, non-aligned)",
           bad == 0, f"{tests} tests, {bad} failures")
    # C_7 and C_8 against the logarithm of the constant
    worst7 = worst8 = 0.0
    for B, CW, C2 in ((2000, 1, 1), (2000, 100, 1e4), (5000, 1e6, 1)):
        C7 = 5 * B * math.log(2 * CW) + 8 * B * math.log(C2) + 8 * B * math.log(2 * B) + 18 * B + math.log(12 * B) + 5
        C8 = 3.6 * C7 * (8.2 + math.log2(4 * B))
        for lmi in np.geomspace(1e-4, 1e6, 60):  # log(1/mu)
            L = math.log(12) + lmi
            for sig in (1.0, 2.0, 7.5, 50.0):
                n = math.ceil(sig * B * L)
                for lti in (1e-8, 0.5, 3.0, 40.0, 1e3, 1e5):  # log(1/tau)
                    X = (2 * n + 1) * lti + 4 * n * math.log(C2 * n) + math.log(4 * (n + 1)) + sig * lmi
                    logc = math.log(2) + lmi + 2 * math.log(20 / 19) + (2 * n + 1) * (math.log(2 * CW) + lmi) + log1pexp(X)
                    worst7 = max(worst7, logc / (C7 * sig * L * (L + math.log(sig) + lti)))
            n = math.ceil(B * L)
            y = math.log(2) + lmi
            for lli in (0.0, 1e-3, 1.0, 10.0, 1e4):  # log(1/ell)
                expo = C7 * L * (L + math.log(2 * n) + lli)
                worst8 = max(worst8, expo / (C8 * y * (y + lli)))
    report("Theorem 9.1 (C_7) and Corollary 9.2 (C_8): explicit constants bound the exact logarithms", worst7 <= 1 and worst8 <= 1,
           f"max ratios {worst7:.3f} (C_7), {worst8:.3f} (C_8)")


# ---------------------------------------------------------------------------
# Remark 8.9: T_E is block diagonal on span{phi_k}, with the r-block 2^{-s} m(G) I (exact sign enumeration).
# ---------------------------------------------------------------------------
def check_remark89():
    S = [-2, 4]
    R = [-1, 0, 3, 7]
    eps = {-2: -1, 4: 1}
    freqs = S + R
    K = 2048
    th = (np.arange(K) + 0.5) / K
    Gmask = ((th > 0.1) & (th < 0.27)) | ((th > 0.6) & (th < 0.63))
    mG = Gmask.mean()
    E = np.exp(2j * np.pi * np.outer(freqs, th))
    T = np.zeros((len(freqs), len(freqs)), dtype=complex)
    npat = 2 ** len(freqs)
    for pat in range(npat):
        xi = np.array([1 if (pat >> j) & 1 else -1 for j in range(len(freqs))])
        if any(xi[freqs.index(j)] != eps[j] for j in S):
            continue
        Phi = xi[:, None] * E
        T += (Phi[:, Gmask] @ Phi[:, Gmask].conj().T) / K / npat
    s = len(S)
    ok = np.allclose(T[s:, s:], 2.0**-s * mG * np.eye(len(R)), atol=1e-12) and np.allclose(T[:s, s:], 0, atol=1e-12)
    ok = ok and np.allclose(T[:s, :s].diagonal(), 2.0**-s * mG, atol=1e-12)
    lam = np.linalg.eigvalsh(T)
    report("Remark 8.9: on span{phi_k}, T_E = 2^{-s}(Gram of p on G) (+) 2^{-s} m(G) I (exact sign enumeration, b = 0)", ok,
           f"min eigenvalue / mu(E) = {lam.min() / (2.0**-s * mG):.4f}")


if __name__ == "__main__":
    check_lemma81_exhaustive()
    check_lemma81_continuous()
    check_remark82()
    check_dichotomy()
    check_constants8()
    check_dp()
    check_cor15()
    check_arcs()
    check_remark89()
    print("\n" + ("ALL PASS" if not FAIL else "FAILED: " + "; ".join(FAIL)))
    sys.exit(1 if FAIL else 0)
