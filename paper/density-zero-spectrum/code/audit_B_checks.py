"""Hostile audit B: independent checks of constructor_B.md (evidence only, not proof).

Run: OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 audit_B_checks.py > audit_B_checks_out.txt

A. (S1), (S2) and the stronger separation conditions of Remark 5.7, exactly (Fractions), for k_j = W theta^j.
B. Pisot example theta = (5+sqrt29)/2: algebra, the bound 1/(theta-1) + 1/theta, and an enumeration of Lambda_{<=14}.
C. Exact coverage at adversarial periods c = 11^a W / 2^m for theta = 11/2 (all fractional parts are rationals with
   denominator 11^{a-1} 2^{J-m}; the sumset is computed exactly on Z/DZ). Full skeleton and tails Lambda_{[N,J]}.
D. Proposition 6: growth of the fibres K(alpha) = {n : alpha + n c in Lambda + [-W, W]} for theta = 11/2.
E. Theorem 1(3): the constant kappa_A in |D_A(x)| <= (2A+1)(1 - kappa_A ||x||^2).
F. Proposition 7, Step 1: the norm identity with phases, by quadrature.
"""
import math
import sys
from fractions import Fraction

import mpmath as mp
import numpy as np

out = []
p = out.append


# ---------------------------------------------------------------- A
def check_sep(theta, A, W=Fraction(1), factor=4, Jmax=80):
    """min over J<=Jmax of k_J - factor*(r_J+W) (exact), and C_J/k_J at Jmax."""
    r = Fraction(0)
    worst = None
    for J in range(1, Jmax + 1):
        kJ = W * theta ** J
        gap = kJ - factor * (r + W)
        rel = gap / kJ
        worst = rel if worst is None or rel < worst else worst
        r += A * kJ
    CJ = (2 * A + 1) ** (Jmax - 1)
    return worst, float(Fraction(CJ) / (W * theta ** Jmax))


p("# A. exact (S1)/(S2) and Remark 5.7 conditions, k_j = W theta^j, W = 1, J <= 80")
cases = [(Fraction(11, 2), 1), (Fraction(21, 4), 1), (Fraction(13, 2), 1), (Fraction(19, 2), 2), (Fraction(27, 2), 3),
         (Fraction(5), 1), (Fraction(49, 10), 1)]
for th, A in cases:
    worst, c2 = check_sep(th, A)
    p(f"theta={th} A={A}: min_J (k_J-4(r_J+W))/k_J = {float(worst):+.5f} (S1 {'OK' if worst > 0 else 'FAILS'}); "
      f"C_80/k_80 = {c2:.3e}; 4A/(theta-1) = {float(4 * A / (th - 1)):.4f}")
for d in range(2, 7):
    th = Fraction(8 * d - 5, 2)
    worst, _ = check_sep(th, 1, factor=4 * (d - 1))
    p(f"Cor 5.5 d={d}: theta={th}: min_J (k_J-4(d-1)(r_J+W))/k_J = {float(worst):+.5f}")
worst, _ = check_sep(Fraction(19, 2), 1, factor=8)
p(f"Cor 5.6 r=1: theta=19/2: min_J (k_J-8(r_J+W))/k_J = {float(worst):+.5f}")

# ---------------------------------------------------------------- B
p("\n# B. Pisot example")
mp.mp.dps = 60
th = (5 + mp.sqrt(29)) / 2
thp = (5 - mp.sqrt(29)) / 2
p(f"theta^2-5theta-1 = {mp.nstr(th ** 2 - 5 * th - 1, 5)}; theta*theta' = {mp.nstr(th * thp, 10)}")
Lmax = max(abs(th ** n + thp ** n - mp.nint(th ** n + thp ** n)) for n in range(0, 60))
p(f"max_n<60 |theta^n+theta'^n - nearest integer| = {mp.nstr(Lmax, 5)}")
bound = 1 / (th - 1)
p(f"sum_n>=1 |theta'|^n = 1/(theta-1) = {mp.nstr(bound, 8)}; + W/c = 1/theta = {mp.nstr(1 / th, 8)}; "
  f"total = {mp.nstr(bound + 1 / th, 8)} (< 0.432: {bound + 1 / th < mp.mpf('0.432')})")
fr = [float(mp.frac(th ** (j - 1))) for j in range(1, 15)]
pts = np.zeros(1)
for f in fr:
    pts = np.concatenate([(pts + m * f) % 1.0 for m in (-1, 0, 1)])
dist = np.minimum(pts, 1 - pts)
p(f"Lambda_<=14, c = theta W: max ||lambda/c|| = {dist.max():.6f}; points with ||lambda/c|| + 1/theta > 0.432: "
  f"{int(np.sum(dist + 1 / float(th) > 0.432))}")

# ---------------------------------------------------------------- C
p("\n# C. exact coverage for theta = 11/2, W = 1, A = 1, at c = 11^a / 2^m (c > 2W)")


def frac_mod_D(a, m, j, D_exp2, D_exp11):
    """k_j/c = 11^(j-a) 2^(m-j) as a residue modulo 1 on the grid (1/D)Z, D = 11^D_exp11 * 2^D_exp2 (exact)."""
    q = Fraction(11) ** (j - a) * Fraction(2) ** (m - j)
    D = 11 ** D_exp11 * 2 ** D_exp2
    v = q * D
    assert v.denominator == 1, (a, m, j)
    return int(v.numerator % D), D


DMAX = 6 * 10 ** 7


def max_level(a, m, N, want):
    """Largest Jmax <= want such that the exact grid 11^{a-N} 2^{Jmax-m} has at most DMAX points."""
    e11 = max(a - N, 0)
    J = want
    while J > N and 11 ** e11 * 2 ** max(J - m, 0) > DMAX:
        J -= 1
    return J


def coverage_level(a, m, N, Jmax, W=1):
    """Least J in [N, Jmax] with Lambda_[N,J] + [-W,W] + cZ = R (exact on the grid), else None; also last max gap."""
    c = Fraction(11) ** a / Fraction(2) ** m
    e11 = max(a - N, 0)
    e2 = max(Jmax - m, 0)
    D = 11 ** e11 * 2 ** e2
    assert D <= DMAX
    S = np.zeros(D, dtype=bool)
    S[0] = True
    half = Fraction(W) / c * D
    for J in range(N, Jmax + 1):
        x, _ = frac_mod_D(a, m, J, e2, e11)
        if x:
            S = S | np.roll(S, x) | np.roll(S, -x)
        idx = np.flatnonzero(S)
        gaps = np.diff(np.concatenate([idx, [idx[0] + D]]))
        g = int(gaps.max())
        if Fraction(g) <= 2 * half:
            return J, g / D, D
    return None, g / D, D


rows = []
for a in range(1, 6):
    for m in range(0, 14):
        c = Fraction(11) ** a / Fraction(2) ** m
        if c <= 2 or c > 2 * 10 ** 5:
            continue
        Jm = max_level(a, m, 1, m + 22)
        J, g, D = coverage_level(a, m, 1, Jm)
        rows.append((a, m, float(c), J))
        p(f"c = 11^{a}/2^{m} = {float(c):.4f}: full skeleton covered at level J = {J} (levels computed <= {Jm}; "
          f"log_3 c = {math.log(float(c), 3):.2f}, m + log_2 c = {m + math.log2(float(c)):.1f})")
uncov = [r for r in rows if r[3] is None]
p(f"not covered within the computed levels: {len(uncov)} of {len(rows)}: {[(r[0], r[1]) for r in uncov]}")
p("tails (Theorem 1(2) with smear W, start index N > m, i.e. all 'vanishing' levels removed):")
for a, m in ((1, 0), (2, 3), (3, 2), (3, 5), (4, 6), (5, 8)):
    for N in (m + 1, m + 4):
        Jm = max_level(a, m, N, N + 20)
        J, g, D = coverage_level(a, m, N, Jm)
        c = Fraction(11) ** a / Fraction(2) ** m
        p(f"  c = 11^{a}/2^{m} = {float(c):.4f}, tail from N = {N}: covered at J = {J} "
          f"(levels used {None if J is None else J - N + 1}; computed up to {Jm})")
p("tails with small smear: max gap of Lambda_[N,N+L]/c mod 1 (Theorem 1(2) needs -> 0):")
for a, m in ((2, 3), (4, 6)):
    N = m + 1
    c = Fraction(11) ** a / Fraction(2) ** m
    for L in (8, 12, 16):
        assert max_level(a, m, N, N + L) == N + L
        J, g, D = coverage_level(a, m, N, N + L, W=Fraction(1, 10 ** 9))
        p(f"  c = {float(c):.4f}, N = {N}, levels N..N+{L}: max gap = {g:.3e} (3^-(L+1) = {3.0 ** -(L + 1):.1e}, "
          f"2^-(L+1) = {2.0 ** -(L + 1):.1e})")

# ---------------------------------------------------------------- D
p("\n# D. Proposition 6: fibre counts, theta = 11/2, W = 1, A = 1, s = log3/log5.5 = %.4f" % (math.log(3) / math.log(5.5)))
J = 12
lam = np.zeros(1)
for j in range(1, J + 1):
    k = 5.5 ** j
    lam = np.concatenate([lam - k, lam, lam + k])
lam.sort()
k_next = 5.5 ** (J + 1)
s = math.log(3) / math.log(5.5)
for c in (3.0, 2 * math.pi, 50.0):
    Nmax = int((0.74 * k_next - 2 - c) / c)
    for alpha in (0.0, 0.37 * c, 0.81 * c):
        y = (lam - alpha) / c
        n = np.rint(y)
        sel = np.abs(y - n) * c <= 1.0
        K = np.sort(n[sel].astype(np.int64))
        K = K[np.abs(K) <= Nmax]
        Ns = [10 ** e for e in range(3, 9) if 10 ** e <= Nmax]
        cnt = [int(np.sum(np.abs(K) <= N)) for N in Ns]
        slope = (math.log(cnt[-1]) - math.log(cnt[1])) / (math.log(Ns[-1]) - math.log(Ns[1]))
        win = []
        for N in Ns[:-1]:
            left = np.searchsorted(K, K - 2 * N, side="left")
            ok = K - 2 * N >= -Nmax
            win.append(int((np.arange(K.size) - left + 1)[ok].max()))
        ratios_low = [cn / N ** s for cn, N in zip(cnt, Ns)]
        ratios_up = [w / N ** s for w, N in zip(win, Ns[:-1])]
        p(f"c={c:.3f} alpha/c={alpha / c:.2f}: centred counts {cnt} (N=1e3..); fitted exponent {slope:.4f}; "
          f"count/N^s in [{min(ratios_low):.3f},{max(ratios_low):.3f}]; max-window/N^s in "
          f"[{min(ratios_up):.3f},{max(ratios_up):.3f}]; #pos={int(np.sum(K > 0))}, #neg={int(np.sum(K < 0))}")

# ---------------------------------------------------------------- E
p("\n# E. Theorem 1(3): kappa_A = min_x (1 - |D_A(x)|/(2A+1)) / ||x||^2")
x = np.linspace(1e-6, 0.5, 2_000_001)
for A in (1, 2, 3, 5):
    D = 1 + 2 * sum(np.cos(2 * np.pi * n * x) for n in range(1, A + 1))
    kap = np.min((1 - np.abs(D) / (2 * A + 1)) / x ** 2)
    p(f"A={A}: kappa_A ~ {kap:.4f}; small-x value 4pi^2 A(A+1)/6 = {4 * math.pi ** 2 * A * (A + 1) / 6:.4f}")

# ---------------------------------------------------------------- F
p("\n# F. Proposition 7 Step 1: ||F_J||^2 = int |f0|^2 prod(1 + a_j^2/2) with phases (quadrature)")
W0, Wj = 0.2, [0.1, 0.1, 0.1]
Wp = W0 + sum(Wj)
ks = [3.0, 15.0, 80.0]
assert ks[0] > 4 * Wp and ks[1] > 4 * (ks[0] + Wp) and ks[2] > 4 * (ks[0] + ks[1] + Wp)
phis = [0.3, 1.7, -2.2]
bs = [1.3, 0.8, 2.0]
L, h = 3000.0, 2.0e-3
t = np.arange(-L, L, h)
f0 = np.sinc(W0 * t / 2) ** 2
a = [b * np.sinc(w * t / 2) ** 2 for b, w in zip(bs, Wj)]
F = f0.copy()
G = np.abs(f0) ** 2
for j in range(3):
    F = F * (1 + a[j] * np.cos(2 * np.pi * ks[j] * t + phis[j]))
    G = G * (1 + a[j] ** 2 / 2)
lhs = np.sum(np.abs(F) ** 2) * h
rhs = np.sum(G) * h
p(f"||F_3||^2 = {lhs:.6f}, int|f0|^2 prod(1+a_j^2/2) = {rhs:.6f}, relative difference {abs(lhs - rhs) / rhs:.2e} "
  f"(amplitudes up to 2 > 1, so factors change sign)")

print("\n".join(out))
