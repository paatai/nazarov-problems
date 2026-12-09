"""Numerical checks for the version-2 additions to main.tex (Sections 8 and 9).

Single-threaded; standard library, numpy and mpmath. Run:
    nice -n 10 timeout 600 python3 check_v2.py > check_v2.txt
Each check prints PASS/FAIL; the script exits with status 1 if any check fails.
These are spot checks of statements that are proved in the paper, not proofs.

Paper numbering (version 2): Lemma 8.1 (gain count), Remark 8.2 (equality cases),
Lemma 8.3 (cheap or sparse step; threshold x_*, K_C, K_S, C_5), Proposition 8.5
(log D <= Lambda_* + C_6 L^3 log L), Corollary 8.6 (doubling up to log log),
proof of Theorem 1.4 and Corollary 1.5, Remark 8.9 (atom x G, b = 0),
Theorem 9.1 (constant C_7), Corollary 9.2 (constant C_8; progressions in arcs).
"""
import math
import random
import sys
from fractions import Fraction

import numpy as np
from mpmath import mp, mpf, log as mlog, ceil as mceil, exp as mexp, log1p as mlog1p

FAILED = []
mp.dps = 60


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        FAILED.append(name)


def logaddexp0(a):
    """log(1 + e^a) for a float a (stable)."""
    return a + math.log1p(math.exp(-a)) if a > 0 else math.log1p(math.exp(a))


# ---------------------------------------------------------------------------
# Threshold x_* of Lemma 8.3: 64 B x L(x) <= 1 and L(x) >= 2e for 0 < x <= x_*.
# ---------------------------------------------------------------------------
def x_star(B):
    f = lambda x: 64 * B * x * math.log(12 / x) - 1
    lo, hi = 1e-300, 1e-2
    if f(hi) <= 0:
        return 1e-2
    for _ in range(300):
        mid = math.sqrt(lo * hi)
        if f(mid) <= 0:
            lo = mid
        else:
            hi = mid
    return lo


def check_xstar():
    for B in (2000, 5000, 1e5):
        xs = x_star(B)
        L = math.log(12 / xs)
        ok = 64 * B * xs * L <= 1 and L >= 2 * math.e and xs <= 1e-2
        # monotonicity of x L(x) on (0, 1]: derivative log(12/x) - 1 > 0
        grid = np.geomspace(1e-300, 1.0, 20001)
        vals = grid * np.log(12 / grid)
        ok = ok and bool(np.all(np.diff(vals) > 0))
        # n(x) >= 25 at x_* (used in step (iii)), x <= 1/(32 n(x)) on (0, x_*]
        Lg = np.linspace(L, 700, 20001)
        n = np.ceil(B * Lg)
        xg = 12 * np.exp(-Lg)
        ok = ok and bool(np.all(32 * n * xg <= 1)) and math.ceil(B * L) >= 25
        check(f"x_* for B={B:g}", ok, f"x_* = {xs:.4e}, L(x_*) = {L:.4f} (>= 2e = {2*math.e:.4f}), n(x_*) = {math.ceil(B*L)}")
    check("x_* = 4.5e-7 is admissible for B=2000",
          64 * 2000 * 4.5e-7 * math.log(12 / 4.5e-7) <= 1 and math.log(12 / 4.5e-7) >= 2 * math.e)


# ---------------------------------------------------------------------------
# Grid choice in Lemma 8.3 (exact rational arithmetic).
# ---------------------------------------------------------------------------
def check_grid():
    rng = random.Random(1)
    bad = 0
    count = 0
    for n in (5, 6, 7, 10, 100, 2000, 34000, 10**5):
        Mn = 8 * n**5
        taus = []
        for _ in range(400):
            e = rng.uniform(0, 1)
            # tau in (0, 1/(2n)], log-uniform over many decades
            q = Fraction(1, 2 * n) * Fraction(int(10**6 * 10 ** (-12 * e)) + 1, 10**6 + 1)
            taus.append(q)
        # near the switch M_n tau = 1 and near integer values of 1/(M_n tau)
        for k in (1, 2, 3, 17):
            for d in (Fraction(-1, 10**9), Fraction(0), Fraction(1, 10**9)):
                t = Fraction(1, k * Mn) * (1 + d)
                if 0 < t <= Fraction(1, 2 * n):
                    taus.append(t)
        for tau in taus:
            count += 1
            if Mn * tau <= 1:
                N = math.floor(1 / (Mn * tau))
                M = 1 / (N * tau)
                ok = N >= 1 and Mn <= M < 2 * Mn
            else:
                N = 1
                M = 1 / tau
                ok = 2 * n <= M < Mn
            ok = ok and 1 < M <= 16 * n**5 and N * M * tau == 1 and M * tau >= 2 * n * tau
            ok = ok and (N == 1 or M >= Mn)
            # leak coefficient in case (C): s_0 N n^3 = n^4 / M <= 1/(8n) if N >= 2
            if N >= 2:
                ok = ok and Fraction(n**4) / M <= Fraction(1, 8 * n)
            bad += not ok
    check("grid choice of Lemma 8.3 (N, M, leak coefficient), exact arithmetic", bad == 0, f"{count} cases, {bad} failures")
    ok = all(n**3 - 1 >= 32 * n for n in range(6, 100001))
    check("n^3 - 1 >= 32 n for 6 <= n <= 10^5 (and hence for all n >= 6)", ok)


# ---------------------------------------------------------------------------
# C_5 of Lemma 8.3 against the exact log K_C, log K_S.
# ---------------------------------------------------------------------------
def C5_formula(B, CW, C2):
    return B * (5 * math.log(CW) + 8 * math.log(C2) + 48 * math.log(2 * B) + 62) + math.log(48 * B) + 2


def logK(B, CW, C2, L, sparse):
    n = math.ceil(B * L)
    loginvx = L - math.log(12)
    logY = (2 * n + 1) * math.log(16 * n**5) + 4 * n * math.log(C2 * n) + math.log(4 * (n + 1)) + loginvx
    if sparse:
        logX = (2 * n + 1) * (math.log(CW) + 2 * loginvx)
    else:
        logX = (2 * n + 1) * math.log(CW * n**3)
    return logaddexp0(logX + logaddexp0(logY))


def check_C5():
    B = 2000
    Ls = math.log(12 / x_star(B))
    for CW, C2 in ((1, 1), (10, 10), (1000, 1000), (1, 10**6)):
        C5 = C5_formula(B, CW, C2)
        worstC = worstS = 0.0
        for L in np.geomspace(Ls, 1e6, 3001):
            worstC = max(worstC, logK(B, CW, C2, L, False) / (C5 * L * math.log(L)))
            worstS = max(worstS, logK(B, CW, C2, L, True) / (C5 * L * L))
        check(f"log K_C <= C_5 L log L and log K_S <= C_5 L^2, B=2000, C_W={CW:g}, C_2={C2:g}",
              worstC <= 1 and worstS <= 1, f"C_5 = {C5:.4e}; max ratios {worstC:.3f}, {worstS:.3f}")


# ---------------------------------------------------------------------------
# Proposition 8.5: the two inequalities of the induction, with exact differences.
# ---------------------------------------------------------------------------
def check_induction():
    B = 2000
    Ls = math.log(12 / x_star(B))
    for CW, C2 in ((1, 1), (1000, 1000)):
        C5 = C5_formula(B, CW, C2)
        C6 = max(1.0, B * C5 / 0.29)
        phi = lambda u: u**3 * mlog(u)
        worst1 = worst2 = mpf("inf")
        for Lf in np.geomspace(Ls, 1e6, 2001):
            L = mpf(Lf)
            n = int(mceil(B * L))
            Lpsi = L - mlog1p(mpf(1) / (4 * n))
            L2 = L - mlog(2)
            d1 = C6 * (phi(L) - phi(Lpsi))
            d2 = C6 * (phi(L) - phi(L2))
            worst1 = min(worst1, d1 / logK(B, CW, C2, Lf, False))
            worst2 = min(worst2, d2 / logK(B, CW, C2, Lf, True))
        check(f"F(x)-F(psi(x)) >= log K_C(x), F(x)-F(2x) >= log K_S(x) on L in [L_*, 1e6], C_W=C_2={CW}",
              worst1 >= 1 and worst2 >= 1, f"C_6 = {C6:.4e}; min ratios {float(worst1):.3f}, {float(worst2):.4g}")
    # the elementary constants used in steps (iii) and (iv)
    Lg = np.geomspace(2 * math.e, 1e8, 200001)
    ok = bool(np.all((Lg - 0.01) ** 2 >= 0.99 * Lg**2)) and bool(np.all(np.log(Lg - 0.01) >= np.log(Lg) - 0.002))
    ok = ok and bool(np.all(np.log(Lg) - 0.002 >= 0.99 * np.log(Lg))) and 3 * 0.99 * 0.99 >= 2.9
    ok = ok and bool(np.all(Lg - math.log(2) >= 0.87 * Lg)) and math.log(0.87) >= -0.14
    ok = ok and bool(np.all(np.log(Lg) - 0.14 >= 0.86 * np.log(Lg))) and 3 * 0.87**2 * 0.86 >= 1.9
    ok = ok and 1.9 * math.log(2) >= 1.3
    nn = np.arange(1, 10**6 + 1, dtype=float)
    ok = ok and bool(np.all(np.log1p(1 / (4 * nn)) >= 1 / (5 * nn)))
    check("elementary constants of the induction (0.99, 2.9, 0.87, 0.86, 1.9, 1.3, log(1+1/(4n)) >= 1/(5n))", ok)


# ---------------------------------------------------------------------------
# Corollary 8.6, Theorem 1.4 and Corollary 1.5: elementary inequalities.
# ---------------------------------------------------------------------------
def check_elementary():
    ok = all(math.ceil(math.log(2) / math.log1p(1 / (4 * n))) <= 4 * n for n in range(5, 200001))
    ok = ok and all(math.ceil(math.log(2) / math.log1p(1 / (4 * n))) <= 4 * n for n in np.geomspace(2e5, 1e12, 2000).astype(np.int64))
    check("Corollary 8.6: ceil(log 2 / log(1 + 1/(4n))) <= 4n for n >= 5 (n <= 2e5 all, sampled to 1e12)", ok)
    y = np.geomspace(math.log(2), 1e8, 100001)
    L = np.log(6) + y
    ok = bool(np.all(L <= 3.6 * y))
    ys = y[y >= math.log(2 / x_star(2000))]
    ok = ok and bool(np.all(np.log(3.6 * ys) <= 2 * np.maximum(1, np.log(ys)))) and 2 * 3.6**3 <= 94
    ok = ok and bool(np.all(np.maximum(1, np.log(y)) <= np.log(math.e + y)))
    check("Theorem 1.4: L(nu) <= 3.6 log(2/nu); log L(nu) <= 2 max{1, log log(2/nu)} for nu <= x_*; 2*3.6^3 <= 94; max{1,log y} <= log(e+y)", ok)
    ok = 2 * 3.6**2 <= 26
    lam = np.geomspace(1e-8, 1e12, 200001)
    g = np.log(math.e + lam) / np.sqrt(lam)
    ok = ok and bool(np.all(np.diff(g) < 0))
    worst = float("inf")
    for A in np.geomspace(1, 1e6, 61):
        for p in np.geomspace(1, 1e6, 61):
            lp = (A * p) ** 3 * math.log(math.e + p)
            worst = min(worst, math.log(math.e + A**3) + 4 * math.log(math.e + p) - math.log(math.e + lp))
    ok = ok and worst >= 0
    ps = np.geomspace(1, 200, 4001)
    ok = ok and all(math.log(6 * p) + math.lgamma(6 * p) <= 6 * p * math.log(12 * p) for p in ps)
    check("Corollary 8.6 and 1.5(c): 2*3.6^2 <= 26; log(e+l)/sqrt(l) decreasing; log(e+lambda_p) bound; 6p Gamma(6p) <= (12p)^{6p}",
          ok, f"min slack of the log(e+lambda_p) bound = {worst:.3g}")


# ---------------------------------------------------------------------------
# Lemma 8.1, exact integer check; Remark 8.2 equality cases; case (S) count.
# ---------------------------------------------------------------------------
def random_section(rng, K):
    kind = rng.randrange(5)
    G = np.zeros(K, dtype=bool)
    if kind == 0:  # random arcs
        for _ in range(rng.randrange(1, 12)):
            a = rng.randrange(K)
            ln = rng.randrange(1, max(2, K // rng.choice([2, 8, 32, 128])))
            G[(a + np.arange(ln)) % K] = True
    elif kind == 1:  # dust
        p = rng.choice([0.002, 0.02, 0.1, 0.5, 0.9])
        G = np.array([rng.random() < p for _ in range(K)])
    elif kind == 2:  # Cantor-type: intersection of periodic sets
        G[:] = True
        for q in (2, 8, 32):
            eta = rng.choice([0.1, 0.25, 0.5])
            th = np.arange(K) / K
            G &= ((q * th) % 1.0) >= eta
    elif kind == 3:  # alternating blocks
        b = rng.choice([1, 2, 4, 8, 16])
        G = ((np.arange(K) // b) % 2 == 0)
    else:  # empty or full
        G[:] = rng.random() < 0.5
    return G


def check_lemma81():
    rng = random.Random(7)
    K = 512
    divisors = [d for d in range(1, K + 1) if K % d == 0]
    trials = viol = 0
    worst = Fraction(0)
    viol1 = 0
    violS = 0
    for _ in range(4000):
        P = rng.randrange(1, 5)
        secs = [random_section(rng, K) for _ in range(P)]
        N = rng.choice(divisors)
        lenJ = K // N
        s = rng.randrange(0, lenJ + 1)
        gam = Fraction(rng.randrange(1, 65), 64)
        bet = Fraction(rng.randrange(1, 65), 64)
        lhs = 0
        Wm = EBg = EBb = Gtot = 0
        Wm_N1 = EB_N1 = 0
        for G in secs:
            Gs = np.roll(G, s)
            lhs += int(np.sum(Gs & ~G))
            cnt = G.reshape(N, lenJ).sum(axis=1)
            white_g = np.array([Fraction(int(c), lenJ) >= gam for c in cnt])
            white_b = np.array([Fraction(int(c), lenJ) >= bet for c in cnt])
            Wmask = np.repeat(white_g, lenJ)
            Wm += int(np.sum(Wmask & ~G))
            EBg += int(np.sum(G & ~Wmask))
            EBb += int(np.sum(G & ~np.repeat(white_b, lenJ)))
            Gtot += int(np.sum(G))
            # case (S) count: m(W_{g'} \ G) >= (1/g - 1)[m(G cap B_g) - m(G cap B_{g'})] for g' < g
            g_hi, g_lo = max(gam, bet), min(gam, bet)
            if g_lo < g_hi:
                wl = np.repeat(np.array([Fraction(int(c), lenJ) >= g_lo for c in cnt]), lenJ)
                wh = np.repeat(np.array([Fraction(int(c), lenJ) >= g_hi for c in cnt]), lenJ)
                lhsS = int(np.sum(wl & ~G))
                rhsS = (1 / g_hi - 1) * (int(np.sum(G & ~wh)) - int(np.sum(G & ~wl)))
                violS += lhsS < rhsS
                violS += not (int(np.sum(G & ~wl)) < g_lo * K or int(np.sum(G & ~wl)) == 0)
            # N = 1 sharper form
            white1 = Fraction(int(G.sum()), K) >= gam
            if white1:
                Wm_N1 += int(np.sum(~G))
            else:
                EB_N1 += int(np.sum(G))
        rhs = Wm + EBg + EBb + Fraction(s * N, K) / bet * Gtot
        trials += 1
        if lhs > rhs:
            viol += 1
        elif rhs > 0:
            worst = max(worst, Fraction(lhs) / rhs)
        # N = 1 statement: Delta_s <= mu(W \ E) + mu(E cap B) for every shift s in [0, K]
        s1 = rng.randrange(0, K + 1)
        lhs1 = sum(int(np.sum(np.roll(G, s1) & ~G)) for G in secs)
        viol1 += lhs1 > Wm_N1 + EB_N1
    check("Lemma 8.1 (exact, Z/512, 1-4 atoms, random N | 512, s <= 512/N, gamma, beta)", viol == 0,
          f"{trials} configurations, {viol} violations, max LHS/RHS = {float(worst):.4f}")
    check("Lemma 8.1 for N = 1 without the beta and leak terms (exact)", viol1 == 0, f"{trials} configurations, {viol1} violations")
    check("case (S) count of Lemma 8.3 per section (exact)", violS == 0, f"{violS} violations")
    # Remark 8.2: the two equality cases
    K = 1024
    G = np.zeros(K, dtype=bool)
    G[: K // 2] = True
    lhs = int(np.sum(np.roll(G, K // 2) & ~G))
    rhs = int(np.sum(~G)) + 0  # N = 1, gamma <= 1/2: T is white, W \ E = complement
    ok = lhs == rhs == K // 2
    for N in (2, 8, 64, 512):
        lenJ = K // N
        G = ((np.arange(K) // lenJ) % 2 == 0)
        for s in (0, 1, lenJ // 3, lenJ):
            lhs = int(np.sum(np.roll(G, s) & ~G))
            leak = Fraction(s * N, K) * int(G.sum())  # gamma = beta = 1: only the leak term is nonzero
            ok = ok and lhs == leak
    check("Remark 8.2: equality in Lemma 8.1 (half circle with N = 1; alternating intervals with gamma = beta = 1)", ok)


# Exact arithmetic for finite unions of half-open intervals [a, b) of T = [0, 1), Fraction endpoints.
def _norm(ivs):
    ivs = sorted((a, b) for a, b in ivs if a < b)
    out = []
    for a, b in ivs:
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def _shift(ivs, s):
    """(G + s) mod 1 for 0 <= s < 1."""
    res = []
    for a, b in ivs:
        a2, b2 = a + s, b + s
        if b2 <= 1:
            res.append((a2, b2))
        elif a2 >= 1:
            res.append((a2 - 1, b2 - 1))
        else:
            res += [(a2, Fraction(1)), (Fraction(0), b2 - 1)]
    return _norm(res)


def _meas(ivs):
    return sum((b - a for a, b in ivs), Fraction(0))


def _inter(X, Y):
    return _norm([(max(a, c), min(b, d)) for a, b in X for c, d in Y])


def _minus(X, Y):
    res = []
    for a, b in X:
        pieces = [(a, b)]
        for c, d in Y:
            new = []
            for p, q in pieces:
                if d <= p or c >= q:
                    new.append((p, q))
                else:
                    new += [iv for iv in ((p, c), (d, q)) if iv[0] < iv[1]]
            pieces = new
        res += pieces
    return _norm(res)


def check_remark82_single():
    """Remark 8.2(a): E = Omega x J_0 with gamma = beta = 1 and 0 <= s <= 1/N gives equality for every N >= 2."""
    rng = random.Random(5)
    bad = count = 0
    for N in range(2, 201):
        G = [(Fraction(0), Fraction(1, N))]
        parts = [[(Fraction(i, N), Fraction(i + 1, N))] for i in range(N)]
        gam = bet = Fraction(1)
        white_g = [_meas(_inter(G, J)) >= gam * Fraction(1, N) for J in parts]
        white_b = [_meas(_inter(G, J)) >= bet * Fraction(1, N) for J in parts]
        W = _norm([iv for J, w in zip(parts, white_g) if w for iv in J])
        Bg = _norm([iv for J, w in zip(parts, white_g) if not w for iv in J])
        Bb = _norm([iv for J, w in zip(parts, white_b) if not w for iv in J])
        ss = [Fraction(0), Fraction(1, N), Fraction(1, 2 * N), Fraction(1, 3 * N)]
        ss += [Fraction(rng.randrange(0, q + 1), q * N) for q in (7, 101, 10**6 + 3) for _ in range(3)]
        for s in ss:
            lhs = _meas(_minus(_shift(G, s), G))
            terms = (_meas(_minus(W, G)), _meas(_inter(G, Bg)), _meas(_inter(G, Bb)), s * N / bet * _meas(G))
            count += 1
            bad += not (lhs == sum(terms) == s and terms[:3] == (0, 0, 0))
    check("Remark 8.2(a): equality in Lemma 8.1 for E = Omega x J_0, gamma = beta = 1, every 2 <= N <= 200 (exact interval arithmetic)",
          bad == 0, f"{count} cases (N odd and even, s in [0, 1/N]), {bad} failures")


# ---------------------------------------------------------------------------
# Remark 8.9: the identity int_E |f|^2 = 2^{-s} (int_G |P|^2 + m(G) ||r||^2) for E = X x G.
# ---------------------------------------------------------------------------
def check_remark89():
    rng = np.random.default_rng(3)
    S = [0, 1, 3]
    R = [2, 5, 6, 9]
    freqs = S + R
    a = rng.normal(size=len(freqs)) + 1j * rng.normal(size=len(freqs))
    Kth = 4096
    th = np.arange(Kth) / Kth
    G = np.zeros(Kth, dtype=bool)
    for _ in range(5):
        st = rng.integers(Kth)
        G[(st + np.arange(rng.integers(20, 400))) % Kth] = True
    mG = G.mean()
    eps = {0: 1, 1: -1, 3: 1}
    E = np.exp(2j * np.pi * np.outer(freqs, th))
    lhs = 0.0
    npat = 2 ** len(freqs)
    for pat in range(npat):
        xi = np.array([1 if (pat >> j) & 1 else -1 for j in range(len(freqs))])
        if any(xi[freqs.index(j)] != eps[j] for j in S):
            continue
        f = (a * xi) @ E
        lhs += np.sum(np.abs(f[G]) ** 2) / Kth / npat
    Pp = sum(a[freqs.index(j)] * eps[j] * E[freqs.index(j)] for j in S)
    normr2 = sum(abs(a[freqs.index(k)]) ** 2 for k in R)
    rhs = 2.0 ** (-len(S)) * (np.sum(np.abs(Pp[G]) ** 2) / Kth + mG * normr2)
    check("Remark 8.9: int_E|f|^2 = 2^{-s}(int_G|P|^2 + m(G)||r||^2) (exact enumeration of signs)",
          abs(lhs - rhs) <= 1e-10 * abs(rhs), f"lhs = {lhs:.12f}, rhs = {rhs:.12f}")


# ---------------------------------------------------------------------------
# Theorem 9.1 (C_7) and Corollary 9.2 (C_8; progressions in unions of long arcs).
# ---------------------------------------------------------------------------
def C7_formula(B, CW, C2):
    return 5 * B * math.log(2 * CW) + 8 * B * math.log(C2) + 8 * B * math.log(2 * B) + 18 * B + math.log(12 * B) + 5


def logconst91(B, CW, C2, logmu_inv, sigma, logtau_inv):
    L = math.log(12) + logmu_inv
    n = math.ceil(sigma * B * L)
    inner = (2 * n + 1) * logtau_inv + 4 * n * math.log(C2 * n) + math.log(4 * (n + 1)) + sigma * logmu_inv
    return (math.log(2) + logmu_inv + 2 * math.log(20 / 19) + (2 * n + 1) * (math.log(2 * CW) + logmu_inv)
            + logaddexp0(inner))


def check_thm91():
    B = 2000
    ok = True
    worst = 0.0
    for CW, C2 in ((1, 1), (10, 10), (1000, 1000)):
        C7 = C7_formula(B, CW, C2)
        for lmi in np.geomspace(1e-3, 1e5, 121):  # log(1/mu), mu in (0, 0.999]
            for sigma in (1, 1.5, 3, 10, 100):
                for lti in np.concatenate(([1e-6, 1e-3, 0.1], np.geomspace(1, 1e6, 25))):  # log(1/tau)
                    L = math.log(12) + lmi
                    bound = C7 * sigma * L * (L + math.log(sigma) + lti)
                    r = logconst91(B, CW, C2, lmi, sigma, lti) / bound
                    worst = max(worst, r)
        ok = ok and worst <= 1
    check("Theorem 9.1: explicit C_7 bounds the log of the constant (B=2000; C_W=C_2 in {1,10,1000})", ok, f"max ratio {worst:.3f}")
    # Corollary 9.2: C_8 = 3.6 C_7 (8.2 + log_2(4B)), with tau = ell/(2n), sigma = 1
    worst = 0.0
    for CW, C2 in ((1, 1), (1000, 1000)):
        C7 = C7_formula(B, CW, C2)
        C8 = 3.6 * C7 * (8.2 + math.log2(4 * B))
        for lmi in np.geomspace(1e-3, 1e5, 81):
            L = math.log(12) + lmi
            n = math.ceil(B * L)
            for lli in np.concatenate(([0.0, 1e-3], np.geomspace(1e-2, 1e6, 40))):  # log(1/ell)
                lti = math.log(2 * n) + lli
                exponent = C7 * L * (L + lti)
                y = math.log(2) + lmi
                worst = max(worst, exponent / (C8 * y * (y + lli)))
    check("Corollary 9.2: C_8 = 3.6 C_7 (8.2 + log2(4B)) bounds the exponent", worst <= 1, f"max ratio {worst:.3f}")
    # progressions inside unions of arcs of length >= ell (exact, cells)
    rng = random.Random(11)
    K = 4096
    bad = 0
    for _ in range(300):
        ell = rng.choice([8, 16, 64, 256])
        n = rng.choice([2, 3, 5, 9])
        G = np.zeros(K, dtype=bool)
        for _ in range(rng.randrange(1, 10)):
            a = rng.randrange(K)
            G[(a + np.arange(rng.randrange(ell, 4 * ell))) % K] = True
        for t in range(1, ell // (2 * n) + 1):
            A = G.copy()
            for k in range(1, n + 1):
                A &= np.roll(G, -k * t)
            bad += 2 * int(A.sum()) < int(G.sum())
    check("Corollary 9.2: m(cap_k (G - kt)) >= m(G)/2 for unions of arcs of length >= ell, t <= ell/(2n) (exact)", bad == 0, f"{bad} failures")


if __name__ == "__main__":
    check_xstar()
    check_grid()
    check_C5()
    check_induction()
    check_elementary()
    check_lemma81()
    check_remark82_single()
    check_remark89()
    check_thm91()
    print(f"\n{'ALL PASS' if not FAILED else 'FAILED: ' + ', '.join(FAILED)}")
    sys.exit(1 if FAILED else 0)
