"""Checks of explicit constants and finite claims in main.tex.

Single-threaded; runs in well under a minute.  Usage: python3 check_constants.py
"""
import cmath
import math
from fractions import Fraction

import mpmath

mpmath.mp.dps = 60
results = []


def check(name, ok):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)


# Theorem 3.1 (Nazarov's periodic estimate): constants.
A2 = 5.3e6
A1 = 1024 * A2
check("1941504 = 2*632*6*8*16*2", 2 * 632 * 6 * 8 * 16 * 2 == 1941504)
check("1941504*e < 5.28e6 < A''", 1941504 * math.e < 5.28e6 < A2)
check("384e/pi <= 333", 384 * math.e / math.pi <= 333)
check("(4n+5)^(1/2) <= 3^n, 1<=n<=500", all(math.sqrt(4 * n + 5) <= 3 ** n for n in range(1, 501)))
check("8(n+1)^2(4n+5)/632 <= 4^n, 1<=n<=500",
      all(8 * (n + 1) ** 2 * (4 * n + 5) <= 632 * 4 ** n for n in range(1, 501)))
check("4(n+1)(16e/pi)^(2n)+1 <= (4n+5)(16e/pi)^(2n)", all(
    4 * (n + 1) * (16 * math.e / math.pi) ** (2 * n) + 1 <= (4 * n + 5) * (16 * math.e / math.pi) ** (2 * n)
    for n in range(1, 60)))

# Remark 3.3 (Bernstein-Walsh): Green function of the complement of an arc of
# normalized length l, pole at infinity, evaluated at the opposite point.
ok = True
for l in [1e-4, 1e-3, 0.01, 0.05, 0.1, 0.3, 0.6]:
    a = math.tan(math.pi * l / 2)
    s0 = -1j  # image of z = infinity under s = -i (z-1)/(z+1)
    # Joukowski map of the complement of [-a, a] onto |w| > 1; g(infinity, s0) = log|w(s0)|.
    root = cmath.sqrt(s0 * s0 - a * a)
    w = max((s0 + root) / a, (s0 - root) / a, key=abs)
    g = math.log(abs(w))
    ok &= abs(g - math.log(1 / math.tan(math.pi * l / 4))) < 1e-9
check("Green function max = log cot(pi l/4)", ok)
check("(4/pi) arctan(delta/4e) < delta for delta in (0,1/16]",
      all((4 / math.pi) * math.atan(d / (4 * math.e)) < d for d in [k / 16000 for k in range(1, 1001)]))

# Lemma 5.4 (lattice shifts) and Theorem 5.8 / Corollary 5.9 arithmetic.
check("1/2 + (9/8)(128/119) < 1.711", Fraction(1, 2) + Fraction(9, 8) * Fraction(128, 119) < Fraction(1711, 1000))
check("1.711/4 < 0.428", Fraction(1711, 4000) < Fraction(428, 1000))
check("2*36/35 = 72/35", Fraction(2 * 36, 35) == Fraction(72, 35))
check("1 - 72/280 >= 0.742 >= 8/11", Fraction(1) - Fraction(72, 280) >= Fraction(742, 1000) >= Fraction(8, 11))
check("(11/8)^5 <= 5 and (11/8)^2 <= 2", Fraction(11, 8) ** 5 <= 5 and Fraction(11, 8) ** 2 <= 2)
check("192*64 = 12288 <= 5 A_1", 192 * 64 == 12288 <= 5 * A1)
check("1+n(n+1) <= 3n^2, n>=1", all(1 + n * (n + 1) <= 3 * n * n for n in range(1, 1000)))
check("8 e R < 22 R", 8 * math.e < 22)
check("(1+1/n)^n < e", all((1 + 1 / n) ** n < math.e for n in range(1, 2000)))


# Lemma 5.6(b) (jump lemma), exhaustive for small parameters.
def jump_ok(nmax=6, Qmax=72):
    for n in range(1, nmax + 1):
        for Q in range(2, Qmax + 1):
            for r in range(1, Q):  # r = rho*Q
                if r * (n + 1) > Q or (Q - r) % 2:
                    continue
                for s in range(r, (Q - r) // n + 1):
                    for b in range(Q):
                        block = {(b + i) % Q for i in range(r)}
                        for N0 in block:
                            for j in list(range(-n, 0)) + list(range(1, n + 1)):
                                if (N0 + j * s) % Q in block or abs(j * s) >= Q:
                                    return False
    return True


check("Lemma 5.6(b) exhaustive (n<=6, Q<=72)", jump_ok())

# Remark 5.7: n+1 frequencies.
ok = True
for n in range(1, 8):
    s, x0 = mpmath.mpf("0.37"), mpmath.mpf("0.11")
    p = lambda x: sum(mpmath.e ** (2j * mpmath.pi * l * (x - x0) / ((n + 1) * s)) for l in range(n + 1)) / (n + 1)
    ok &= abs(p(x0) - 1) < 1e-40 and all(abs(p(x0 + j * s)) < 1e-40 for j in range(-n, n + 1) if j)
check("Remark 5.7 counterexample", ok)


# Swiss cheese on the grid of d_{L+1}-cells (all sets are unions of such cells).
def swiss(M, N1, Q, r, L):
    """Indicator of E_SC on Z/(N1*Q^L); rho = r/Q, d_1 = 1/N1, I = [0, M d_1)."""
    size = N1 * Q ** L
    lo = (Q - r) // 2
    E = [False] * size
    for c in range(size):
        if c >= M * Q ** L:
            continue
        inside = True
        for j in range(1, L + 1):
            cells_dj = Q ** (L - j + 1)  # d_j measured in d_{L+1}-cells
            pos = (c % cells_dj) // Q ** (L - j)  # index of the d_{j+1}-cell inside the d_j-cell
            if lo <= pos < lo + r:
                inside = False
                break
        E[c] = inside
    return E


def mu_Et(E, n, t):
    size = len(E)
    return sum(1 for x in range(size) if all(E[(x + k * t) % size] for k in range(n + 1)))


ok = True
worst = 1.0
for (M, N1, Q, r, L) in [(3, 12, 18, 2, 2), (4, 10, 18, 2, 2), (5, 16, 27, 3, 2), (3, 9, 18, 2, 3)]:
    E = swiss(M, N1, Q, r, L)
    m = sum(E)
    size = len(E)
    if not (Fraction(1, N1) < Fraction(m, 2 * size)):
        continue
    for n in range(1, 5):
        for j in range(1, L + 1):
            step = Q ** (L - j)  # d_{j+1} in cells
            tmax = Fraction(Q ** (L - j + 1), 4 * n)  # d_j/(4n) in cells
            t = step
            while t <= tmax:
                ratio = mu_Et(E, n, t) / m
                worst = min(worst, ratio)
                ok &= ratio >= 0.572
                t += step
check("Lemma 5.4 on sample sets (min ratio %.4f >= 0.572)" % worst, ok)

# Proposition 5.3 (obstruction): with rho = 1/(n+1), every progression x + k t*, k <= n, meets a level-L hole.
ok = True
for n in range(1, 6):
    for s in range(1, 4):
        Q = 4 * (n + 1) * s  # rho*Q = 4s with rho = 1/(n+1)
        r = 4 * s
        sub = 7  # test points on a grid finer than the d_{L+1}-cells
        dL = Q * sub  # d_L in units of d_{L+1}/sub
        tstar = Fraction(dL, n + 1)
        lo, hi = Fraction((Q - r) * sub, 2), Fraction((Q + r) * sub, 2)
        for x in range(dL):
            ok &= any(lo <= (x + k * tstar) % dL < hi for k in range(n + 1))
check("Proposition 5.3: every progression with step d_L/(n+1) meets a level-L hole", ok)


# Lemma 6.1 (Erdos-Turan sets) and Proposition 6.3.
def primes(upto):
    return [p for p in range(3, upto + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def R_of(S):
    S = sorted(S)
    cnt = {}
    for a in S:
        for b in S:
            if a != b:
                cnt[a - b] = cnt.get(a - b, 0) + 1
    return max(cnt.values()) if cnt else 0


def S_p(p):
    return [2 * p * k + (k * k % p) for k in range(p)]


ok = True
for p in primes(60):
    S = S_p(p)
    ok &= R_of(S) == 1 and min(b - a for a, b in zip(S, S[1:])) >= p + 1 and max(S) < 2 * p * p
check("Lemma 6.1: R(S_p)=1, gaps >= p+1, S_p in [0,2p^2), odd p <= 60", ok)

p1 = 3
B1 = [5 * p1 * p1 + a for a in S_p(p1)]
X2 = max(B1)
p2 = next(q for q in primes(10 ** 4) if q > max(2 * X2 + 1, p1))
B2 = [5 * p2 * p2 + a for a in S_p(p2)]
check("Proposition 6.3: R(B_1 u B_2) = 1 (p_1=3, p_2=%d)" % p2, R_of(B1 + B2) == 1)


# Propositions 6.2 and 6.5: eigenvalues of the compression T_J to L^2_{S_p}.
def compression_eigs(S, ell):
    k = len(S)
    T = mpmath.matrix(k, k)
    for a in range(k):
        for b in range(k):
            d = S[a] - S[b]
            T[a, b] = mpmath.mpf(ell) if d == 0 else mpmath.sin(mpmath.pi * d * ell) / (mpmath.pi * d)
    ev = mpmath.eigsy(T, eigvals_only=True)
    return sorted([ev[i] for i in range(k)])


ok = True
for p in [3, 5, 7, 11, 13]:
    ell = mpmath.mpf(2) / (3 * mpmath.pi * mpmath.e ** 2 * p)
    lam_min = compression_eigs(S_p(p), ell)[0]
    ok &= 1 / lam_min >= 1.5 * mpmath.pi * mpmath.e ** (2 * p)
check("Proposition 6.2: C(J_p,S_p) >= (3pi/2) e^{2p}, p in {3,5,7,11,13}", ok)

ok = True
for p in [3, 5, 7, 11, 13]:
    mu = mpmath.mpf(1) / (12 * mpmath.pi * mpmath.e * p)
    ev = compression_eigs(S_p(p), mu)
    thr = mu * p * mpmath.mpf(4) ** (1 - p)
    ok &= sum(1 for x in ev if x <= thr) >= (p + 1) // 2 and thr <= mu / 4
check("Proposition 6.5: >= ceil(p/2) eigenvalues <= mu p 4^(1-p), p in {3,5,7,11,13}", ok)

print()
print("%d checks, %d failed" % (len(results), sum(1 for _, r in results if not r)))
